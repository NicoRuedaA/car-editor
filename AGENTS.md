# car-editor: guía para agentes

Programa para ver, conducir y ajustar los coches de Open City, en Rust y Bevy. Qué es y qué hay en cada carpeta: [README.md](README.md).

## La lista de vehículos, siempre al día

[docs/vehiculos.md](docs/vehiculos.md) tiene que decir lo mismo que `listos/`. **Si añades, quitas, renombras o cambias la ficha de un vehículo que va en git, rehazla en el mismo commit:**

```bash
git add -f listos/<coche> miniaturas/<coche>.png    # la lista solo mira lo que está en git
python3 tools/lista.py
```

- No la cambies a mano: se pierde. Si algo sale mal, se corrige la `ficha.toml` o `tools/lista.py`.
- Un vehículo de un autor nuevo se apunta en `AUTHORS`. Una colección que se descarga aparte, en `COMMUNITY`.
- Si cambia cuántos hay, corrige también los números del README (total y por autor).

## De dónde sale cada cosa

- **car-editor es independiente: no usa ni copia nada de [Open City](https://github.com/NicoRuedaA/open-city).** Es el juego quien lo lleva dentro. Si los dos necesitan algo, vive aquí.
- Lo que hay aquí se comparte con la carpeta `coches/` del juego. Se cambia aquí o allí, nunca en los dos a la vez, y lo iguala `tools/sincronizar.sh`, de Open City. `README.md`, `AGENTS.md` y `Cargo.toml` son solo de aquí.
- Las PR de `desde-open-city` se integran con *Create a merge commit*, no con *squash*: el script busca ese commit.

## Normas

- Todo vehículo lleva autor, licencia y procedencia en su ficha. Los de @NecesitaTu no llevan licencia libre.
- Documentación en español, con frases cortas y sin jerga. Commits con el formato `feat(zona): …`, también en español.

## Antes de dar algo por hecho

```bash
cargo test --release
python3 tools/lista.py --comprobar
```

Si se ve en pantalla, míralo: `CE_GUION` lo abre sin ventana y saca fotos (README, «Para programar»).
