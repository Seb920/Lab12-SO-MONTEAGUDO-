#include <stdio.h>
#include <string.h>

int main(int argc, char *argv[]) {
    char nombre[8];
    if (argc != 2) {
        printf("Uso: %s <nombre>\n", argv[0]);
        return 1;
    }
    strcpy(nombre, argv[1]);
    printf("Hola, %s\n", nombre);
    return 0;
}
