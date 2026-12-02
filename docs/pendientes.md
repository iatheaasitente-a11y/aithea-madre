# Pendientes

Lista corta de lo que falta. Cuando algo se termine, se mueve a un apunte en el historial del [README](../README.md) y se actualiza el documento que corresponda.

- [ ] Hacer **privado** este repositorio (ahora es público y describe la red de casa).
- [ ] En **win2** (`desktop-21gtfc0`): reiniciar (o reinstalar Tailscale) hasta que salga de «NoState», y entonces **copiar la clave SSH** del Acer.
- [ ] Cambiar la **contraseña local temporal** de los usuarios Windows por una fuerte y, cuando las claves funcionen en las dos máquinas, poner `PasswordAuthentication no` en `sshd_config`.
- [ ] Anotar CPU y RAM de **los dos Windows**.
- [ ] Confirmar **qué Windows** tiene la GTX 1060 y Ollama (`win1` / `desktop-6n2o00q` o `win2` / `desktop-21gtfc0`).
- [ ] Dejar funcionando el **acceso remoto a Ollama**: `OLLAMA_HOST=0.0.0.0`, regla de cortafuegos TCP 11434 solo desde `100.64.0.0/10`, reiniciar Ollama y comprobar con `netstat` que escucha en `0.0.0.0:11434`. Luego, desde el Acer: `curl http://NOMBRE:11434/api/tags`.
- [ ] Entender por qué **win1** va por **relé** (~110 ms) y, si está en la misma casa, intentar un camino directo. También: por qué win2 no alcanzaba el puerto 22 de win1.
- [ ] Terminar de comprobar `~/oficina.sh` y el alias `win2` cuando Tailscale en win2 esté bien.
- [ ] Volver a mirar el controlador NVIDIA (en noviembre era 560.94) y si Ollama usa CUDA o Vulkan.

Ya hecho (2 de diciembre de 2026, noche): hardware del Acer; usuario SSH de win2 (`alex`); SSH con clave a win1.
