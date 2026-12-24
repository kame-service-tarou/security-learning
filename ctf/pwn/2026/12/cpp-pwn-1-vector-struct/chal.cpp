// g++ chal.cpp -o chal -no-pie -std=c++17
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <iostream>

char buf[0x10];
std::vector<char> v = {'g','o','a','t'};
char flag[0x40];

int main(void) {
    FILE *f = fopen("flag.txt", "r");
    if (!f || !fgets(flag, sizeof(flag), f)) {
        std::cout << "open flag.txt failed. please open a ticket";
        exit(1);
    }

    std::cin >> buf;
    std::cout << v.data() << '\n';
}

__attribute__((constructor))
void setup() {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
}
