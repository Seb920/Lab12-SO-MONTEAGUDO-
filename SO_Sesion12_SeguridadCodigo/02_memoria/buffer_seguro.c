#include <stdio.h>
#include <string.h>

int main(int argc, char *argv[]) {
    char nombre[8];
    if (argc != 2) {
        printf("Uso: %s <nombre>\n", argv[0]);
        return 1;
    }
    snprintf(nombre, sizeof(nombre), "%s", argv[1]);
    nombre[sizeof(nombre) - 1] = '\0';
    printf("Hola, %s\n", nombre);
    return 0;
}
