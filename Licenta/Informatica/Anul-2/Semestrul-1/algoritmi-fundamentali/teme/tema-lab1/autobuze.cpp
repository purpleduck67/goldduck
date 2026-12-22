#include <bits/stdc++.h>
using namespace std;

vector<int> parinte;

int gaseste(int x) {
    while (parinte[x] != x) {
        parinte[x] = parinte[parinte[x]];
        x = parinte[x];
    }
    return x;
}

int main() {
    ifstream fin("autobuze.in");
    ofstream fout("autobuze.out");

    int n;
    fin >> n;
    vector<int> numar(n);
    for (int &x : numar) fin >> x;
    sort(numar.begin(), numar.end());
    int maxim = numar.back();
    parinte.resize(n);
    iota(parinte.begin(), parinte.end(), 0);
    int nr_trasee = n;

    for (int i = 0; i < n; i++) {
        for (int multiplu = 2 * numar[i]; multiplu <= maxim; multiplu += numar[i]) {
            auto it = lower_bound(numar.begin(), numar.end(), multiplu);
            if (it == numar.end()) break;
            if (*it != multiplu) continue;
            int a = gaseste(i), b = gaseste(it - numar.begin());
            if (a != b) {
                parinte[a] = b;
                nr_trasee--;
            }
        }
    }

    fout << nr_trasee << "\n";
    return 0;
}