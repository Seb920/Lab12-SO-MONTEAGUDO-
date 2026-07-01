#include <stdlib.h>
#include <stdio.h>

int main(void) {
    int *datos = malloc(10 * sizeof(int));
    if (datos == NULL) {
        perror("malloc");
        return 1;
    }
    datos[10] = 99;
    printf("Prueba terminada\n");
    return 0;
}
