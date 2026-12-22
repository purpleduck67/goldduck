#include <algorithm>
#include <fstream>
#include <vector>

using namespace std;

void scrie_lista(ostream& iesire, const vector<int>& noduri) {
    iesire << noduri.size() << '\n';
    for (size_t i = 0; i < noduri.size(); ++i) {
        if (i != 0) {
            iesire << ' ';
        }
        iesire << noduri[i];
    }
    iesire << '\n';
}

int main() {
    ifstream intrare("pamant.in");
    ofstream iesire("pamant.out");

    int n, m;
    intrare >> n >> m;
    vector<vector<int>> graf(n + 1);
    for (int i = 0; i < m; ++i) {
        int x, y;
        intrare >> x >> y;
        graf[x].push_back(y);
        graf[y].push_back(x);
    }

    vector<int> timp(n + 1), low(n + 1);
    vector<size_t> urmator(n + 1);
    vector<char> vulnerabil(n + 1, false);
    vector<int> echipe, stiva;
    stiva.reserve(n);
    int ceas = 0;

    for (int start = 1; start <= n; ++start) {
        if (timp[start] != 0) {
            continue;
        }

        echipe.push_back(start);
        int copii_radacina = 0;
        timp[start] = low[start] = ++ceas;
        stiva.push_back(start);

        while (!stiva.empty()) {
            int nod = stiva.back();
            if (urmator[nod] == graf[nod].size()) {
                stiva.pop_back();
                if (!stiva.empty()) {
                    int parinte = stiva.back();
                    low[parinte] = min(low[parinte], low[nod]);
                    if (parinte != start && low[nod] >= timp[parinte]) {
                        vulnerabil[parinte] = true;
                    }
                }
                continue;
            }

            int vecin = graf[nod][urmator[nod]++];
            if (timp[vecin] == 0) {
                if (nod == start) {
                    ++copii_radacina;
                }
                timp[vecin] = low[vecin] = ++ceas;
                stiva.push_back(vecin);
            } else {
                low[nod] = min(low[nod], timp[vecin]);
            }
        }
        vulnerabil[start] = copii_radacina >= 2;
    }

    vector<int> copii;
    for (int nod = 1; nod <= n; ++nod) {
        if (vulnerabil[nod]) {
            copii.push_back(nod);
        }
    }
    scrie_lista(iesire, echipe);
    scrie_lista(iesire, copii);
}
