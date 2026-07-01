#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <string.h>
#include <limits.h>

#define MAX_LINEA   256
#define MAX_NUMEROS 100

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Uso: %s <archivo_numeros>\n", argv[0]);
        return 1;
    }

    /* --- Validar fopen --- */
    FILE *archivo = fopen(argv[1], "r");
    if (archivo == NULL) {
        fprintf(stderr, "Error al abrir '%s': %s\n", argv[1], strerror(errno));
        return 2;
    }

    /* --- Validar malloc --- */
    long *numeros = malloc(MAX_NUMEROS * sizeof(long));
    if (numeros == NULL) {
        fprintf(stderr, "Error: no se pudo reservar memoria.\n");
        fclose(archivo);
        return 3;
    }

    /* --- Leer y convertir numeros con strtol --- */
    char linea[MAX_LINEA];
    int cantidad = 0;

    while (fgets(linea, sizeof(linea), archivo) != NULL
           && cantidad < MAX_NUMEROS) {
        char *fin = NULL;
        errno = 0;
        long numero = strtol(linea, &fin, 10);

        /* Validar strtol */
        if (errno != 0 || fin == linea || (*fin != '\n' && *fin != '\0')) {
            fprintf(stderr, "Linea invalida ignorada: '%s'", linea);
            continue;
        }

        numeros[cantidad++] = numero;
    }

    /* --- Mostrar resultados --- */
    printf("Numeros leidos: %d\n", cantidad);
    for (int i = 0; i < cantidad; i++) {
        printf("  [%d] = %ld\n", i, numeros[i]);
    }

    /* --- Liberar memoria --- */
    free(numeros);

    /* --- Validar fclose --- */
    if (fclose(archivo) != 0) {
        fprintf(stderr, "Error al cerrar el archivo: %s\n", strerror(errno));
        return 4;
    }

    return 0;
}
