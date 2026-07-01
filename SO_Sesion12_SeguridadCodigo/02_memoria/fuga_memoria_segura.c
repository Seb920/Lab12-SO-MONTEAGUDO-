#include <stdlib.h>
#include <stdio.h>

int main(void) {
    int *datos = malloc(10 * sizeof(int));
    if (datos == NULL) {
        perror("malloc");
        return 1;
    }
    datos[9] = 99;   /* índice correcto: 0..9 */
    printf("Prueba terminada\n");
    free(datos);
    return 0;
}
