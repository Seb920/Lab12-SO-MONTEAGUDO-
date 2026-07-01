#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Uso: %s <edad>\n", argv[0]);
        return 1;
    }
    char *fin = NULL;
    errno = 0;
    long edad = strtol(argv[1], &fin, 10);
    if (errno != 0 || *fin != '\0' || edad < 0 || edad > 120) {
        fprintf(stderr, "Entrada invalida. Use una edad entre 0 y 120.\n");
        return 2;
    }
    printf("Edad aceptada: %ld\n", edad);
    return 0;
}
