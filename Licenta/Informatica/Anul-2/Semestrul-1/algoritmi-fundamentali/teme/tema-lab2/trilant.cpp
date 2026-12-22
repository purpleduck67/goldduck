#include <fstream>
#include <functional>
#include <limits>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

struct Legatura {
    int vecin, cost;
};

struct Rezultat {
    vector<long long> distanta;
    vector<int> parinte;
};

Rezultat dijkstra(const vector<vector<Legatura>>& graf, int sursa) {
    const long long INF = numeric_limits<long long>::max() / 4;
    Rezultat rezultat = {vector<long long>(graf.size(), INF), vector<int>(graf.size())};
    using Stare = pair<long long, int>;
    priority_queue<Stare, vector<Stare>, greater<Stare>> coada;
    rezultat.distanta[sursa] = 0;
    coada.push({0, sursa});

    while (!coada.empty()) {
        long long distanta = coada.top().first;
        int nod = coada.top().second;
        coada.pop();
        if (distanta != rezultat.distanta[nod]) {
            continue;
        }
        for (const Legatura& legatura : graf[nod]) {
            int vecin = legatura.vecin;
            long long candidat = distanta + legatura.cost;
            if (candidat < rezultat.distanta[vecin]) {
                rezultat.distanta[vecin] = candidat;
                rezultat.parinte[vecin] = nod;
                coada.push({candidat, vecin});
            }
        }
    }
    return rezultat;
}

int main() {
    ifstream intrare("trilant.in");
    ofstream iesire("trilant.out");

    int n, m, a, b, c;
    intrare >> n >> m >> a >> b >> c;
    vector<vector<Legatura>> graf(n + 1);
    for (int i = 0; i < m; ++i) {
        int x, y, cost;
        intrare >> x >> y >> cost;
        graf[x].push_back({y, cost});
        graf[y].push_back({x, cost});
    }

    Rezultat din_a = dijkstra(graf, a);
    Rezultat din_b = dijkstra(graf, b);
    Rezultat din_c = dijkstra(graf, c);
    int centru = 1;
    long long cost_minim = numeric_limits<long long>::max();
    for (int nod = 1; nod <= n; ++nod) {
        long long cost = din_a.distanta[nod] + din_b.distanta[nod] + din_c.distanta[nod];
        if (cost < cost_minim) {
            cost_minim = cost;
            centru = nod;
        }
    }

    iesire << cost_minim << '\n';
    for (const Rezultat* rezultat : {&din_a, &din_b, &din_c}) {
        vector<int> lant;
        for (int nod = centru; nod != 0; nod = rezultat->parinte[nod]) {
            lant.push_back(nod);
        }
        iesire << lant.size();
        for (int nod : lant) {
            iesire << ' ' << nod;
        }
        iesire << '\n';
    }
}
