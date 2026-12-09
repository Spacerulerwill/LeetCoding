#include <stdbool.h>
#include <stddef.h>
#include <limits.h>

bool isDigit(char ch) {
    return ch >= '0' && ch <= '9';
}

int digitCharToInt(char ch) {
    return ch - (int)'0';
}

int myAtoi(char* s) {
    size_t i = 0;
    // read past trailing whitespace
    while (s[i] == ' ') {
        i += 1;
    }

    // if are now at the end, just zero
    bool negative;
    if (s[i] == '\0') {
        return 0;
    }

    // determine sign
    if (s[i] == '+') {
        negative = false;
        i += 1;
    } else if (s[i] == '-') {
        negative = true;
        i += 1;
    } else {
        negative = false;
    }

    // read digits
    int result = 0;
    while (isDigit(s[i])) {
        int digit = digitCharToInt(s[i]);
        if (negative) {
            if (result < (INT_MIN + digit) / 10) {
                return INT_MIN;
            }
            result = result * 10 - digit;
        } else {
            if (result > (INT_MAX - digit) / 10) {
                return INT_MAX;
            }
            result = result * 10 + digit;

        }
        i += 1;
    }
    return result;
}

// overflow occurs if 
//cur * 10 + digit > INT_MAX
//cur > (INT_MAX - digit) / 10

// underflow occurs if
// cur * 10 - digit < INT_MIn
// cur < (INT_MIN + digit) / 10