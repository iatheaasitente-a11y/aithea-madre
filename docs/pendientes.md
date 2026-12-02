# Pendientes

Lista corta de lo que falta. Cuando algo se termine, se mueve a un apunte en el historial del [README](../README.md) y se actualiza el documento que corresponda.

- [ ] Hacer **privado** este repositorio (ahora es público y describe la red de casa).
- [ ] Anotar el hardware del **Acer** (CPU, RAM, disco).
- [ ] Anotar CPU y RAM de **los dos Windows**.
- [ ] Confirmar **qué Windows** tiene la GTX 1060 y Ollama (`desktop-21gtfc0` o `desktop-6n2o00q`).
- [ ] Confirmar el usuario SSH de `desktop-21gtfc0`.
- [ ] Dejar funcionando el **acceso remoto a Ollama** (la última prueba, el 2 de diciembre de 2026, dio timeout en ambos Windows) y repetir `curl http://NOMBRE:11434/api/tags` desde el Acer.
- [ ] Entender por qué `desktop-6n2o00q` va por **relé** (~110 ms) y, si está en la misma casa, intentar un camino directo.
- [ ] Terminar `~/oficina.sh` y `~/.ssh/config` (alias `win1` / `win2`) en el Acer, y comprobar la sesión tmux `oficina`.
- [ ] Volver a mirar el controlador NVIDIA (en noviembre era 560.94) y si Ollama usa CUDA o Vulkan.
