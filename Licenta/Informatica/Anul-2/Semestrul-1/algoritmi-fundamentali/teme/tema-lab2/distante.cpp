#include <fstream>
#include <queue>
#include <vector>

using namespace std;

bool verifica(istream& intrare) {
    int n, m, sursa;
    intrare >> n >> m >> sursa;
    vector<long long> distanta(n + 1);
    for (int nod = 1; nod <= n; ++nod) {
        intrare >> distanta[nod];
    }

    bool corect = distanta[sursa] == 0;
    vector<vector<int>> strans(n + 1);
    for (int i = 0; i < m; ++i) {
        int x, y, cost;
        intrare >> x >> y >> cost;
        if (distanta[x] + cost < distanta[y] || distanta[y] + cost < distanta[x]) {
            corect = false;
        }
        if (distanta[x] + cost == distanta[y]) {
            strans[x].push_back(y);
        }
        if (distanta[y] + cost == distanta[x]) {
            strans[y].push_back(x);
        }
    }
    if (!corect) {
        return false;
    }

    vector<char> vizitat(n + 1, false);
    queue<int> coada;
    coada.push(sursa);
    vizitat[sursa] = true;
    int accesibile = 0;
    while (!coada.empty()) {
        int nod = coada.front();
        coada.pop();
        ++accesibile;
        for (int vecin : strans[nod]) {
            if (!vizitat[vecin]) {
                vizitat[vecin] = true;
                coada.push(vecin);
            }
        }
    }
    return accesibile == n;
}

int main() {
    ifstream intrare("distante.in");
    ofstream iesire("distante.out");
    int teste;
    intrare >> teste;
    for (int i = 0; i < teste; ++i) {
        iesire << (verifica(intrare) ? "DA" : "NU") << '\n';
    }
}
