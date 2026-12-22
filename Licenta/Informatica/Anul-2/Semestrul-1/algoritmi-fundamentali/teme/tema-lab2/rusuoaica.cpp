#include <fstream>
#include <numeric>
#include <utility>
#include <vector>

using namespace std;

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

int main() {
    ifstream intrare("rusuoaica.in");
    ofstream iesire("rusuoaica.out");

    int n, m, cost_nou;
    intrare >> n >> m >> cost_nou;
    vector<vector<pair<int, int>>> tuneluri(cost_nou + 1);
    long long cost_total = 0;
    for (int i = 0; i < m; ++i) {
        int x, y, cost;
        intrare >> x >> y >> cost;
        cost_total -= cost;
        if (cost <= cost_nou) {
            tuneluri[cost].emplace_back(x, y);
        }
    }

    vector<int> parinte(n + 1), marime(n + 1, 1);
    iota(parinte.begin(), parinte.end(), 0);
    int componente = n;
    for (int cost = 0; cost <= cost_nou; ++cost) {
        for (const auto& tunel : tuneluri[cost]) {
            if (uneste(tunel.first, tunel.second, parinte, marime)) {
                cost_total += 2LL * cost;
                --componente;
            }
        }
    }
    cost_total += 1LL * (componente - 1) * cost_nou;
    iesire << cost_total << '\n';
}
