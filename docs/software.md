# Software

El detalle está en los otros documentos de `docs/`. Resumen:

- **Tailscale** en todas las máquinas, misma cuenta. En win2 está en «NoState» (pendiente de reinicio o reinstalación). Ver [red-tailscale.md](red-tailscale.md).
- **Acer (Arch Linux):** Claude Code (suscripción, sin clave de API), repo en `~/aithea`, tmux (sesión `oficina`), alias SSH `win1` / `win2`. Sin Ollama.
- **Windows:** servidor OpenSSH (servicio `sshd` automático) y regla de cortafuegos «SSH Tailscale». El acceso con clave desde el Acer ya funciona en **win1**; en **win2** la clave está pendiente. Ver [acceso-ssh.md](acceso-ssh.md).
- **Ollama** en el Windows de la GTX 1060, con 11 modelos. El acceso remoto desde el Acer está *pendiente*. Ver [ollama.md](ollama.md).
