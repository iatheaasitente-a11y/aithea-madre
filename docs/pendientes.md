# Pendientes

Lista corta de lo que falta. Cuando algo se termine, se mueve a un apunte en el historial del [README](../README.md) y se actualiza el documento que corresponda. Revisado el 5-12-2026.

- [ ] Hacer **privado** este repositorio (ahora es público y describe la red de casa).
- [ ] Cambiar la **contraseña local temporal** de los usuarios Windows por una fuerte y, como el acceso con clave ya funciona en win1 y en win2, poner `PasswordAuthentication no` en `sshd_config`.
- [ ] Anotar CPU y RAM de **win1**, y CPU, RAM y gráfica de **win2** (el comprobador de `aithea` las enseña; aún no están copiadas aquí).
- [ ] Entender por qué **win1** iba por **relé** el 2-12 (~110 ms) y, si está en la misma casa, intentar un camino directo. No se ha vuelto a medir.
- [ ] Llaves SSH **entre** win1 y win2, y de win1 hacia el Acer: solo con el sí de Thea (hoy el camino comprobado es Acer → win1 y Acer → win2).
- [ ] Instalar Heimdall en win1 (el código está en el repo `heimdall`; el script de `aithea` lo deja con `-ConHeimdall`).

Ya hecho (5 de diciembre de 2026): win1 es la máquina de la GPU y de Ollama; Ollama responde desde el Acer; SSH con clave a win1 y a win2; win2 está en Tailscale (ya no está en «NoState»); `qwen3:4b` al 100 % en la GPU (controlador 582.78).

Ya hecho (2 de diciembre de 2026, noche): hardware del Acer; servidor SSH en los dos Windows; SSH con clave a win1.
