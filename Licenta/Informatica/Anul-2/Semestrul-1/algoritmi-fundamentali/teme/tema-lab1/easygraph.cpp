#include <algorithm>
#include <fstream>
#include <queue>
#include <vector>

using namespace std;

long long rezolva_test(istream& intrare) {
    int n, m;
    intrare >> n >> m;
    vector<int> valori(n);
    for (int& valoare : valori) {
        intrare >> valoare;
    }

    vector<vector<int>> graf(n);
    vector<int> grad_intrare(n);
    for (int i = 0; i < m; ++i) {
        int x, y;
        intrare >> x >> y;
        --x;
        --y;
        graf[x].push_back(y);
        ++grad_intrare[y];
    }
    vector<long long> sume(valori.begin(), valori.end());
    queue<int> coada;
    for (int nod = 0; nod < n; ++nod) {
        if (grad_intrare[nod] == 0) {
            coada.push(nod);
        }
    }

    while (!coada.empty()) {
        int nod = coada.front();
        coada.pop();
        for (int vecin : graf[nod]) {
            sume[vecin] = max(sume[vecin], sume[nod] + valori[vecin]);
            if (--grad_intrare[vecin] == 0) {
                coada.push(vecin);
            }
        }
    }
    return *max_element(sume.begin(), sume.end());
}

int main() {
    ifstream intrare("easygraph.in");
    ofstream iesire("easygraph.out");

    int t;
    intrare >> t;
    for (int i = 0; i < t; ++i) {
        iesire << rezolva_test(intrare) << '\n';
    }
}
