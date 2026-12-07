# Software

El detalle está en los otros documentos de `docs/`. Resumen del 7-12-2026 (noche, con el hardware ya medido).

- **Tailscale** en todas las máquinas, misma cuenta. acer, win1, win2 y win3 están en la red. Ver [red-tailscale.md](red-tailscale.md).
- **Acer (Arch Linux):** Claude Code (suscripción, sin clave de API), repo en `~/aithea`, tmux (sesión `oficina` con 5 paneles), alias SSH `win1` / `win2` / `win3`. Sin Ollama. En SSH, `ServerAliveInterval 30` para evitar cortes. El arranque está en el repo `aithea`: `infra/acer/oficina.sh` (alias `oficina`).
- **Windows:** servidor OpenSSH (servicio `sshd` automático) y regla de cortafuegos «SSH Tailscale». El acceso con clave desde el Acer funciona en **win1** y en **win2**; en **win3** el SSH funciona, pero aún pide contraseña (falta copiar la clave). Ver [acceso-ssh.md](acceso-ssh.md).
- **Ollama 0.40.16** en **win1**, con 11 modelos. Responde desde el Acer. En win2, solo modelos pequeños; en win3, el agente local grande (`qwen3:30b-a3b`) y modelos medios. Ver [ollama.md](ollama.md).
- El plan de instalación (Git, Python, gh, Claude Code, modelos, Vigilante, Panel) está en el repo privado `aithea`, rama `grok/plan-descargas` (incluido `infra/maquinas/win3/` e `infra/acer/oficina.sh`).
