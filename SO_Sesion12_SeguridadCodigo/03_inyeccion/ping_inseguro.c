#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Uso: %s <host>\n", argv[0]);
        return 1;
    }
    char comando[200];
    snprintf(comando, sizeof(comando), "echo Probando host: %s", argv[1]);
    return system(comando);
}
