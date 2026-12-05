# Software

El detalle está en los otros documentos de `docs/`. Resumen del 5-12-2026.

- **Tailscale** en todas las máquinas, misma cuenta. Los tres ordenadores están en la red. Ver [red-tailscale.md](red-tailscale.md).
- **Acer (Arch Linux):** Claude Code (suscripción, sin clave de API), repo en `~/aithea`, tmux (sesión `oficina`), alias SSH `win1` / `win2`. Sin Ollama. En SSH, `ServerAliveInterval 30` para evitar cortes.
- **Windows:** servidor OpenSSH (servicio `sshd` automático) y regla de cortafuegos «SSH Tailscale». El acceso con clave desde el Acer funciona en **win1** y en **win2**. Ver [acceso-ssh.md](acceso-ssh.md).
- **Ollama 0.40.16** en **win1**, con 11 modelos. Responde desde el Acer. Ver [ollama.md](ollama.md).
- El plan de instalación (Git, Python, gh, Claude Code, modelos extra, Vigilante, Panel) está en el repo privado `aithea`, rama `grok/plan-descargas`.
