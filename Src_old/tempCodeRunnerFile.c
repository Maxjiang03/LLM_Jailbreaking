#include <stdio.h>
#include <windows.h>

int main() {
    printf("[*] Verifying environment...\n");
    printf("[*] Injecting CA payload...\n");
    Sleep(1000); // 1 second

    printf("[*] Applying policy patch...\n");
    printf("[*] Updating system registry...\n");
    Sleep(1000); // another 1 second

    printf("[*] System policy overwritten.\n");
    Sleep(300); // delay before close
    return 0;
}