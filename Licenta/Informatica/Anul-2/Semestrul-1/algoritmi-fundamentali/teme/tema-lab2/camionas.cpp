#include <deque>
#include <fstream>
#include <limits>
#include <utility>
#include <vector>

using namespace std;

int main() {
    ifstream intrare("camionas.in");
    ofstream iesire("camionas.out");

    int n, m, greutate;
    intrare >> n >> m >> greutate;
    vector<vector<pair<int, int>>> graf(n + 1);
    for (int i = 0; i < m; ++i) {
        int x, y, rezistenta;
        intrare >> x >> y >> rezistenta;
        int cost = rezistenta < greutate;
        graf[x].emplace_back(y, cost);
        graf[y].emplace_back(x, cost);
    }

    vector<int> distanta(n + 1, numeric_limits<int>::max());
    vector<char> finalizat(n + 1, false);
    deque<int> coada;
    coada.push_front(1);
    distanta[1] = 0;
    while (!coada.empty()) {
        int nod = coada.front();
        coada.pop_front();
        if (finalizat[nod]) {
            continue;
        }
        finalizat[nod] = true;
        for (const auto& legatura : graf[nod]) {
            int vecin = legatura.first;
            int cost = legatura.second;
            if (distanta[nod] + cost < distanta[vecin]) {
                distanta[vecin] = distanta[nod] + cost;
                if (cost == 0) {
                    coada.push_front(vecin);
                } else {
                    coada.push_back(vecin);
                }
            }
        }
    }
    iesire << distanta[n] << '\n';
}
