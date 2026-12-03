// Independent Pfaffian replay for five or seven tensor factors. C++17.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Matrix = std::vector<std::vector<int>>;

int power_mod(int x, int n, int prime) {
    int result = 1;
    x %= prime;
    while (n) {
        if (n % 2) result = result * x % prime;
        x = x * x % prime;
        n /= 2;
    }
    return result;
}

int dimension(int n) {
    int d = 1;
    while (n--) d *= 3;
    return d;
}

// An equal ternary digit makes the entry vanish. An unequal pair fixes its
// local generator. The least-significant digit is the last tensor factor.
int tensor_entry(int row, int column, int copies, const std::vector<int>& weights) {
    int word = 0, sign = 1, place = 1;
    for (int i = 0; i < copies; ++i) {
        int a = row % 3, b = column % 3;
        if (a == b) return 0;
        word += (a + b - 1) * place;
        if (a > b) sign = -sign;
        row /= 3;
        column /= 3;
        place *= 3;
    }
    return sign * weights[word];
}

template <int prime>
int normalise(int x) {
    int y = x % prime;
    return y < 0 ? y + prime : y;
}

int read_upper(const Matrix& a, int i, int j) {
    return i < j ? a[i][j] : -a[j][i];
}

template <int prime>
void set_upper(Matrix& a, int i, int j, int value) {
    if (i < j) a[i][j] = normalise<prime>(value);
    else a[j][i] = normalise<prime>(-value);
}

// Exchange both row and column indices while retaining only the upper triangle.
template <int prime>
void swap_basis(Matrix& a, int x, int y) {
    for (int i = 0; i < static_cast<int>(a.size()); ++i) {
        if (i == x || i == y) continue;
        int left = read_upper(a, x, i);
        int right = read_upper(a, y, i);
        set_upper<prime>(a, x, i, right);
        set_upper<prime>(a, y, i, left);
    }
    a[x][y] = normalise<prime>(-a[x][y]);
}

template <int prime>
int pfaffian(Matrix& a) {
    int n = static_cast<int>(a.size());
    if (n % 2) return 0;
    int pf = 1;
    for (int k = 0; k < n; k += 2) {
        int pivot = k + 1;
        while (pivot < n && a[k][pivot] == 0) ++pivot;
        if (pivot == n) return 0;
        if (pivot != k + 1) {
            swap_basis<prime>(a, k + 1, pivot);
            pf = normalise<prime>(-pf);
        }
        int diagonal = a[k][k+1];
        int reciprocal = power_mod(diagonal, prime - 2, prime);
        pf = pf * diagonal % prime;
        for (int i = k + 2; i < n; ++i) {
            int alpha = normalise<prime>(-a[k][i] * reciprocal);
            int beta = a[k+1][i] * reciprocal % prime;
            if (alpha == 0 && beta == 0) continue;
            for (int j = i + 1; j < n; ++j) {
                a[i][j] = (a[i][j] + alpha * a[k+1][j] + beta * a[k][j]) % prime;
            }
        }
    }
    return pf;
}

template <int prime>
void replay(int copies) {
    int d = dimension(copies);
    std::vector<int> weights(d);
    for (int j = 0; j < d; ++j) weights[j] = power_mod(j+1, 7, 251);
    Matrix minor(d-1, std::vector<int>(d-1, 0));
    for (int i = 0; i < d; ++i) {
        for (int j = i; j < d; ++j) {
            int value = tensor_entry(i, j, copies, weights);
            if (value != -tensor_entry(j, i, copies, weights)) {
                throw std::logic_error("Input breaks skew symmetry");
            }
            if (j < d-1) minor[i][j] = normalise<prime>(value);
        }
    }
    int pf = pfaffian<prime>(minor);
    std::cout << "copies=" << copies << " matrix=" << d << " leading_minor=" << d-1
              << " prime=" << prime << " pfaffian=" << pf
              << " determinant=" << pf * pf % prime << "\n" << std::flush;
}

int main(int argc, char** argv) {
    if (argc != 2 || (std::string(argv[1]) != "5" && std::string(argv[1]) != "7")) {
        std::cerr << "usage: rank_replay 5|7\n";
        return 2;
    }
    int copies = std::atoi(argv[1]);
    replay<101>(copies);
    replay<103>(copies);
}
