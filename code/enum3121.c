/* Direct enumeration of revised ascent sequences of length N avoiding 3121.
   A revised ascent sequence (RAS) is a Cayley permutation x with Ascbot(x) = Nub(x).
   Words are built left to right on standardized values: a new letter is inserted into a
   gap below x_1 (x_1 must stay the maximum), old letters keep their relative order.
   Prefixes containing 3121 are pruned (containment is inherited by extensions).
   Usage: ./enum3121 NMAX            prints |B_N(3121)| for N = 1..NMAX */
#include <stdio.h>
#include <stdlib.h>
#define MAXN 20
static int w[MAXN], isnew[MAXN];
static int N;
static long long cnt;

/* does appending (already placed) w[i] create a 3121 ending at i ? 
   pattern c a b a : c > b > a, last letter is the second a */
static int creates3121(int i) {
    int a = w[i];
    /* find j < k < i with w[j] == a, w[k] > a, and some c > w[k] before j */
    for (int j = 0; j < i; j++) if (w[j] == a) {
        /* need k in (j,i) with w[k] > a and some l < j with w[l] > w[k] */
        int maxbefore = 0;
        for (int l = 0; l < j; l++) if (w[l] > maxbefore) maxbefore = w[l];
        for (int k = j + 1; k < i; k++) if (w[k] > a && w[k] < maxbefore) return 1;
    }
    return 0;
}

static void rec(int i, int d) {
    if (i == N) {
        if (N >= 2 && isnew[N - 1]) return;
        cnt++;
        return;
    }
    int last = w[i - 1], lastnew = isnew[i - 1];
    int top = w[0];
    /* old value v */
    for (int v = 1; v <= d; v++) {
        if (i - 1 >= 1) {
            if (lastnew && !(last < v)) continue;
            if (!lastnew && !(v <= last)) continue;
        }
        w[i] = v; isnew[i] = 0;
        if (creates3121(i)) continue;
        rec(i + 1, d);
    }
    /* new value inserted at gap g (1..top): becomes value g, old values >= g shift up */
    for (int g = 1; g <= top; g++) {
        int last2 = last >= g ? last + 1 : last;
        if (i - 1 >= 1) {
            if (lastnew && !(last2 < g)) continue;
            if (!lastnew && !(g <= last2)) continue;
        }
        for (int k = 0; k < i; k++) if (w[k] >= g) w[k]++;
        w[i] = g; isnew[i] = 1;
        if (!creates3121(i)) rec(i + 1, d + 1);
        for (int k = 0; k < i; k++) if (w[k] > g) w[k]--;
        /* note: entries equal to g after decrement? old entries were shifted from >= g to >= g+1,
           so after decrementing entries > g they return to their original values */
    }
}

int main(int argc, char **argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 12;
    for (N = 1; N <= nmax; N++) {
        cnt = 0;
        w[0] = 1; isnew[0] = 1;
        if (N == 1) cnt = 1; else rec(1, 1);
        printf("%d %lld\n", N, cnt);
        fflush(stdout);
    }
    return 0;
}
