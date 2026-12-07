# Pendientes

Lista corta de lo que falta. Cuando algo se termine, se mueve a un apunte en el historial del [README](../README.md) y se actualiza el documento que corresponda. Revisado el 7-12-2026 (noche).

- [ ] Hacer **privado** este repositorio (ahora es público y describe la red de casa).
- [ ] Cambiar la **contraseña local temporal** de los usuarios Windows por una fuerte y, como el acceso con clave ya funciona en win1 y en win2, poner `PasswordAuthentication no` en `sshd_config`. En win3, primero copiar la clave del Acer (con el sí de Thea) y luego lo mismo.
- [x] Anotar CPU, RAM y gráfica de **win1**, **win2** y **win3** (medido el 7-12-2026; ver [hardware.md](hardware.md)).
- [ ] **win3**: copiar la clave SSH del Acer (con el sí de Thea) para no depender de la contraseña. El alias y el SSH ya funcionan.
- [ ] Entender por qué **win1** iba por **relé** el 2-12 (~110 ms) y, si está en la misma casa, intentar un camino directo. No se ha vuelto a medir.
- [ ] Llaves SSH **entre** Windows, y de un Windows hacia el Acer: solo con el sí de Thea (hoy el camino comprobado es Acer → win1, Acer → win2 y Acer → win3).
- [ ] Instalar Heimdall en win1 (el código está en el repo `heimdall`; el script de `aithea` lo deja con `-ConHeimdall`).
- [ ] Reintentar las descargas de modelos de Ollama en win1 y win2 si sigue el error de certificado del 6-12 (`x509: certificate signed by unknown authority` al bajar blobs de Cloudflare). En win3, terminar el instalador y bajar `qwen3:30b-a3b` (va el último de la lista).

Ya hecho (7 de diciembre de 2026, noche): hardware medido de win1, win2 y win3; papeles de Ollama (win1 principal / win3 agente local grande / win2 solo modelos pequeños); SSH a win3 funciona.

Ya hecho (7 de diciembre de 2026): se apunta win3 en el inventario (nodo remoto) y se añade la tabla de hardware y la plantilla SSH.

Ya hecho (5 de diciembre de 2026): win1 es la máquina de la GPU y de Ollama; Ollama responde desde el Acer; SSH con clave a win1 y a win2; win2 está en Tailscale (ya no está en «NoState»); `qwen3:4b` al 100 % en la GPU (controlador 582.78).

Ya hecho (2 de diciembre de 2026, noche): hardware del Acer; servidor SSH en los dos Windows; SSH con clave a win1.
