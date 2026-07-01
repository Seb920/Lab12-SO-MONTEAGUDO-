#include <stdio.h>
#include <ctype.h>
#include <string.h>

int host_valido(const char *s) {
    size_t n = strlen(s);
    if (n == 0 || n > 60) return 0;
    for (size_t i = 0; i < n; i++) {
        if (!(isalnum((unsigned char)s[i]) || s[i] == '.' || s[i] == '-'))
            return 0;
    }
    return 1;
}

int main(int argc, char *argv[]) {
    if (argc != 2) return 1;
    if (!host_valido(argv[1])) {
        fprintf(stderr, "Host invalido. Solo letras, numeros, punto y guion.\n");
        return 2;
    }
    printf("Host aceptado: %s\n", argv[1]);
    return 0;
}
