#include <algorithm>
#include <fstream>
#include <numeric>
#include <vector>

using namespace std;

int gaseste(int pozitie, vector<int>& urmator) {
    int radacina = pozitie;
    while (urmator[radacina] != radacina) {
        radacina = urmator[radacina];
    }
    while (urmator[pozitie] != pozitie) {
        int parinte = urmator[pozitie];
        urmator[pozitie] = radacina;
        pozitie = parinte;
    }
    return radacina;
}

int main() {
    ifstream intrare("curcubeu.in");
    ofstream iesire("curcubeu.out");

    int n;
    intrare >> n;
    vector<int> a(n), b(n), c(n);
    intrare >> a[1] >> b[1] >> c[1];
    for (int i = 2; i < n; ++i) {
        a[i] = 1LL * a[i - 1] * i % n;
        b[i] = 1LL * b[i - 1] * i % n;
        c[i] = 1LL * c[i - 1] * i % n;
    }

    vector<int> culoare(n), urmator(n + 1);
    iota(urmator.begin(), urmator.end(), 0);
    for (int i = n - 1; i >= 1; --i) {
        int stanga = min(a[i], b[i]);
        int dreapta = max(a[i], b[i]);
        int pozitie = gaseste(stanga, urmator);
        while (pozitie <= dreapta) {
            culoare[pozitie] = c[i];
            urmator[pozitie] = gaseste(pozitie + 1, urmator);
            pozitie = urmator[pozitie];
        }
    }

    for (int i = 1; i < n; ++i) {
        iesire << culoare[i] << '\n';
    }
}
