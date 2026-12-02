# Software

El detalle está en los otros documentos de `docs/`. Resumen:

- **Tailscale** en todas las máquinas, misma cuenta. Ver [red-tailscale.md](red-tailscale.md).
- **Acer (Linux):** Claude Code (suscripción, sin clave de API), repo en `~/aithea`, tmux (sesión `oficina`). Sin Ollama.
- **Windows:** servidor OpenSSH (servicio `sshd` automático) y regla de cortafuegos «SSH Tailscale». Ver [acceso-ssh.md](acceso-ssh.md).
- **Ollama** en el Windows de la GTX 1060, con 11 modelos. El acceso remoto desde el Acer está *pendiente*. Ver [ollama.md](ollama.md).
