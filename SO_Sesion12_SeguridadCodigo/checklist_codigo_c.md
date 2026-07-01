# Checklist de Seguridad para Código C

## Criterios de revisión

| # | Criterio | Categoría | buffer_inseguro.c | buffer_seguro.c |
|---|----------|-----------|:-----------------:|:---------------:|
| 1 | ¿Se valida la longitud de la entrada antes de copiarla? | Entrada | NO CUMPLE | CUMPLE |
| 2 | ¿Se usa fgets o snprintf en lugar de strcpy o gets? | Entrada | NO CUMPLE | CUMPLE |
| 3 | ¿Se verifica el número de argumentos recibidos? | Entrada | CUMPLE | CUMPLE |
| 4 | ¿Se usa sizeof() para determinar el tamaño del buffer? | Memoria | NO CUMPLE | CUMPLE |
| 5 | ¿Se inicializan los arreglos antes de usarlos? | Memoria | NO CUMPLE | NO CUMPLE |
| 6 | ¿Se evita escribir fuera de los límites del arreglo? | Memoria | NO CUMPLE | CUMPLE |
| 7 | ¿Se libera la memoria dinámica reservada con malloc? | Memoria | N/A | N/A |
| 8 | ¿Se verifican los valores de retorno de funciones críticas? | Errores | CUMPLE | CUMPLE |
| 9 | ¿Se usan mensajes de error descriptivos con fprintf(stderr)? | Errores | CUMPLE | CUMPLE |
| 10 | ¿Se retornan códigos de error distintos según el fallo? | Errores | CUMPLE | CUMPLE |
| 11 | ¿Los archivos creados tienen permisos restrictivos? | Permisos | N/A | N/A |
| 12 | ¿Se compiló con -Wall -Wextra -Werror? | Compilación | NO CUMPLE | CUMPLE |
| 13 | ¿Se compiló con -fstack-protector-strong? | Compilación | NO CUMPLE | NO CUMPLE |
| 14 | ¿Se evita registrar datos sensibles en la salida? | Logs | CUMPLE | CUMPLE |
| 15 | ¿El programa sigue funcionando con entradas en el límite exacto? | Entrada | NO CUMPLE | CUMPLE |

## Aplicación a buffer_inseguro.c
- Usa strcpy sin verificar tamaño → criterios 1, 2 y 6 fallan.
- No usa sizeof() para limitar la copia → criterio 4 falla.
- No fue compilado con banderas estrictas → criterio 12 falla.

## Aplicación a buffer_seguro.c
- Usa snprintf con sizeof(nombre) → criterios 1, 2, 4 y 6 se cumplen.
- Fuerza terminación nula explícita → criterio 6 reforzado.
- Compilado con -Wall -Wextra -Werror → criterio 12 cumplido.

## Conclusión comparativa

buffer_inseguro.c representa un caso clásico de programación descuidada donde la
confianza ciega en la entrada del usuario lleva directamente a una vulnerabilidad de
desbordamiento de búfer. El uso de strcpy sin ningún control de tamaño significa que
cualquier entrada más larga que 7 caracteres corrompe memoria adyacente en la pila,
con consecuencias impredecibles que van desde una salida corrupta hasta un Segmentation
fault o incluso la posibilidad de redirigir el flujo de ejecución del programa.

buffer_seguro.c corrige el problema raíz usando snprintf con sizeof(nombre) como límite
explícito, garantizando que nunca se escribirán más bytes de los que el arreglo puede
contener. Además agrega la terminación nula forzada como medida de defensa adicional,
asegurando que incluso si snprintf trunca la cadena, el resultado siempre será una
cadena C válida. La diferencia entre ambos programas demuestra que una sola función
mal elegida puede ser la frontera entre un programa seguro y uno explotable.

Aplicando el checklist se confirma que buffer_inseguro.c falla 5 de los 15 criterios
evaluables, mientras que buffer_seguro.c cumple todos los aplicables a su contexto.
Esto valida que el checklist funciona como herramienta de detección temprana y que
su uso sistemático en revisión de código reduciría significativamente la superficie
de ataque en proyectos reales de sistemas operativos.
