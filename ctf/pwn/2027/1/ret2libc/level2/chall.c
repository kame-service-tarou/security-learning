// gcc -fno-stack-protector -no-pie chall.c -o chall
#include <stdio.h>

char name[0x10] = "";

int main() {
  printf("name> ");
  fgets(name, 0x10, stdin);
  printf("hi %s\n", name);

  char buf[0x20];
  printf("input> ");
  fgets(buf, 0x100, stdin);
  puts("bye");
}

__attribute__((constructor))
void setup() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}