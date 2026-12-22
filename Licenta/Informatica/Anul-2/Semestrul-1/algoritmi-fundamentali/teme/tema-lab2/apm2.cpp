#include <algorithm>
#include <fstream>
#include <numeric>
#include <utility>
#include <vector>

using namespace std;

struct Muchie {
    int x, y, cost;
};

int gaseste(int nod, vector<int>& parinte) {
    while (nod != parinte[nod]) {
        parinte[nod] = parinte[parinte[nod]];
        nod = parinte[nod];
    }
    return nod;
}

bool uneste(int x, int y, vector<int>& parinte, vector<int>& marime) {
    x = gaseste(x, parinte);
    y = gaseste(y, parinte);
    if (x == y) {
        return false;
    }
    if (marime[x] < marime[y]) {
        swap(x, y);
    }
    parinte[y] = x;
    marime[x] += marime[y];
    return true;
}

int maxim_pe_drum(int x, int y, const vector<int>& nivel,
                 const vector<vector<int>>& stramos,
                 const vector<vector<int>>& maxim) {
    int raspuns = 0;
    int niveluri = static_cast<int>(stramos.size());
    if (nivel[x] < nivel[y]) {
        swap(x, y);
    }

    int diferenta = nivel[x] - nivel[y];
    for (int k = 0; k < niveluri; ++k) {
        if (diferenta & (1 << k)) {
            raspuns = max(raspuns, maxim[k][x]);
            x = stramos[k][x];
        }
    }
    if (x == y) {
        return raspuns;
    }

    for (int k = niveluri - 1; k >= 0; --k) {
        if (stramos[k][x] != stramos[k][y]) {
            raspuns = max(raspuns, max(maxim[k][x], maxim[k][y]));
            x = stramos[k][x];
            y = stramos[k][y];
        }
    }
    return max(raspuns, max(maxim[0][x], maxim[0][y]));
}

int main() {
    ifstream intrare("apm2.in");
    ofstream iesire("apm2.out");

    int n, m, q;
    intrare >> n >> m >> q;
    vector<Muchie> muchii(m);
    for (Muchie& muchie : muchii) {
        intrare >> muchie.x >> muchie.y >> muchie.cost;
    }
    sort(muchii.begin(), muchii.end(), [](const Muchie& a, const Muchie& b) {
        return a.cost < b.cost;
    });

    vector<int> parinte(n + 1), marime(n + 1, 1);
    iota(parinte.begin(), parinte.end(), 0);
    vector<vector<pair<int, int>>> arbore(n + 1);
    for (const Muchie& muchie : muchii) {
        if (uneste(muchie.x, muchie.y, parinte, marime)) {
            arbore[muchie.x].emplace_back(muchie.y, muchie.cost);
            arbore[muchie.y].emplace_back(muchie.x, muchie.cost);
        }
    }

    int niveluri = 1;
    while ((1 << niveluri) <= n) {
        ++niveluri;
    }
    vector<vector<int>> stramos(niveluri, vector<int>(n + 1));
    vector<vector<int>> maxim(niveluri, vector<int>(n + 1));
    vector<int> nivel(n + 1, -1), ordine = {1};
    nivel[1] = 0;
    for (size_t i = 0; i < ordine.size(); ++i) {
        int nod = ordine[i];
        for (const auto& legatura : arbore[nod]) {
            int vecin = legatura.first;
            if (nivel[vecin] == -1) {
                nivel[vecin] = nivel[nod] + 1;
                stramos[0][vecin] = nod;
                maxim[0][vecin] = legatura.second;
                ordine.push_back(vecin);
            }
        }
    }

    for (int k = 1; k < niveluri; ++k) {
        for (int nod = 1; nod <= n; ++nod) {
            int mijloc = stramos[k - 1][nod];
            stramos[k][nod] = stramos[k - 1][mijloc];
            maxim[k][nod] = max(maxim[k - 1][nod], maxim[k - 1][mijloc]);
        }
    }

    for (int i = 0; i < q; ++i) {
        int x, y;
        intrare >> x >> y;
        iesire << maxim_pe_drum(x, y, nivel, stramos, maxim) - 1 << '\n';
    }
}
