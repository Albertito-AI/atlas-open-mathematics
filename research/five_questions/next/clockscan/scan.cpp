// First equal multisets of readings. GNU C++17, no external libraries.
// The polynomial fingerprint only filters candidates. No inference of
// equality is made without comparing the complete multiplicities.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using u32 = std::uint32_t;
using u64 = std::uint64_t;
constexpr u32 largest = 46;
constexpr u64 base = 0x9e3779b97f4a7c15ULL;

bool same_deck(u32 x, u32 y, u32 n) {
    std::array<int, largest> counts{};
    for (u32 m = 2; m <= n; ++m) {
        ++counts[x % m];
        --counts[y % m];
    }
    return std::all_of(counts.begin(), counts.end(), [](int c){return c == 0;});
}

struct Result {
    u32 x, y;   // y = cap+1 if the search finished without a collision.
};

Result first(u32 n, u32 cap, u64 b, u32 slots, u32 parts) {
    // All counts and times used in this file fit in 32 bits. Only unsigned
    // fingerprint arithmetic wraps, intentionally modulo 2^64.
    constexpr u32 block = 1u << 15;
    if (n < 2 || n > largest || slots < 2 || (slots & (slots - 1)) ||
        !parts || (parts & (parts - 1)) || cap > (1u << 29))
        throw std::runtime_error("Invalid bounds");
    std::vector<u64> tab(slots);
    std::vector<u64> jump(block);
    std::array<u64, largest + 1> power{};
    power[0] = 1;
    for (u32 m = 1; m <= n; ++m) power[m] = power[m-1] * b;

    Result best{0, cap + 1};
    for (u32 part = 0; part < parts; ++part) {
        std::fill(tab.begin(), tab.end(), 0);
        u32 used = 0;
        u64 h = n - 1;
        for (u32 start = 0; start < best.y; start += block) {
            // Mark every multiple of each period in this block. At t=0
            // the initial polynomial is known, so jump[0] is ignored there.
            std::fill(jump.begin(), jump.end(), 0);
            for (u32 m = 2; m <= n; ++m) {
                u32 j = (m - start % m) % m;
                for (; j < block; j += m) jump[j] += 1 - power[m];
            }
            for (u32 j = 0; j < block && start + j < best.y; ++j) {
                u32 t = start + j;
                if (t != 0) h = h * b + jump[j];
                // Compare the recurrence against the literal formula
                // at the start, and at each subsequent block boundary.
                if (t < 2*n || j == 0) {
                    u64 direct = 0;
                    for (u32 m = 2; m <= n; ++m) direct += power[t % m];
                    if (direct != h) throw std::logic_error("Recurrence");
                }
                u32 tag = static_cast<u32>(h >> 32);
                if ((tag & (parts - 1)) != part) continue;
                u32 pos = (tag / parts) & (slots - 1);
                // The table packs the tag and t+1 into one 64-bit word.
                // Zero means vacant. Hold every entry, even with a tag
                // identical to a previous one, until exact equality.
                while (tab[pos] != 0) {
                    u32 x = static_cast<u32>(tab[pos]) - 1;
                    if ((tab[pos] >> 32) == tag && same_deck(x, t, n)) {
                        best = Result{x, t};
                        break;
                    }
                    pos = (pos + 1) & (slots - 1);
                }
                if (t == best.y) break;
                if (++used >= slots) throw std::overflow_error("Table full");
                tab[pos] = (static_cast<u64>(tag) << 32) | (t + 1);
            }
        }
    }
    return best;
}

int main(int argc, char** argv) {
    // With b=1 all tags coincide. This deliberately poor fingerprint
    // must still give the right answer, including when a cap cuts it off.
    auto control = first(10, 200, 1, 512, 2);
    auto short_run = first(10, 170, 1, 512, 2);
    if (control.x != 154 || control.y != 172 || short_run.y != 171)
        throw std::logic_error("Collision control");
    std::string group = argc == 2 ? argv[1] : "";
    if (argc != 2 || (group != "small" && group != "44" &&
                      group != "45" && group != "46")) {
        std::cerr << "Usage: scan small|44|45|46\n";
        return 2;
    }
    u32 lo = group == "small" ? 2 : static_cast<u32>(std::stoul(group));
    u32 hi = group == "small" ? 43 : lo;
    for (u32 n = lo; n <= hi; ++n) {
        // Explicit ceilings selected after exploratory runs. A result
        // at the cap is tested. Failure at the cap would be reported.
        u32 bits = n <= 26 ? 19 : n <= 31 ? 21 : n <= 36 ? 23 : 25;
        u32 slots = 1u << bits;
        u32 parts = n <= 40 ? 1 : n <= 43 ? 2 : 8;
        u32 cap = n <= 36 ? (slots >> 1) - 1 :
                  n <= 40 ? 20'000'000 : n <= 43 ? 48'000'000 :
                  n == 46 ? 110'000'000 : 180'000'000;
        Result r = first(n, cap, base, slots, parts);
        if (r.y > cap)
            std::cout << n << " > " << cap << std::endl;
        else
            std::cout << n << " " << r.x << " " << r.y << std::endl;
    }
}
