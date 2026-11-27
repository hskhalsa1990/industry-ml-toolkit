#import <Foundation/Foundation.h>
#include <math.h>
int main(void) {
    @autoreleasepool {
        for (int i = 0; i < 21; i++)
            for (int j = 0; j < 21; j++) {
                double x = (i - 10) * 0.3, y = (j - 10) * 0.3;
                printf("%.1f,%.1f,%.4f\n", x, y, sin(sqrt(x * x + y * y)));
            }
    }
    return 0;
}
