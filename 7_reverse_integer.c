#include <limits.h>

int reverse(int x){ 
    int reversed = 0;
    while (x != 0) {
        int digit = x % 10;
        // overflow checks
        if (x > 0) {
            if (reversed > (INT_MAX - digit) / 10)
                return 0;
        }
        if (x < 0) {
            if (reversed < (INT_MIN - digit) / 10)
                return 0;
        }
        reversed = (reversed * 10) + digit;
        x /= 10;
    }
    return reversed;
}

// overflow occurs if:
// reversed * 10 + digit > INT_MAX
// reversed > (INT_MAX / 10) - digit

//or

// reversed * 10 + digit < INT_MIN
// reversed < (INT_MIN - digit) / 10