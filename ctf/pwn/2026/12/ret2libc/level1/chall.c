// gcc -fno-stack-protector -fcf-protection=none chall.c -o chall
#include <stdio.h>

int main() {
    char name[30];
    printf("printf = %p\n", printf);
    printf("name:");
    scanf("%s", name);
    return 0;
}

__attribute__((constructor))
void setup() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}