# Runbook: Phase 0 operations

## Start and check

```bash
make setup
cp .env.example .env
make up
uv run acprl doctor
uv run acprl model status
```

`doctor` never loads the model. It exits with code 1 if a service fails.

## Run the acceptance tests

`make accept` loads the model, writes the raw results to `artifacts/phase0/` and regenerates
[phase-0-results.md](../architecture/phase-0-results.md). The model is unloaded at the end, even after
a failure.

## "refusing to load ... GB is available"

The memory guard is working. Free some memory and try again:

1. Run `top -o mem`. Its MEM column includes compressed and swapped memory, which `ps` leaves out.
2. Quit large applications, or restart if a lot of swap is in use.
3. Run `make accept`.

A person may bypass the guard for one run with `uv run acprl phase0 accept --ignore-memory-limits`.
Expect heavy swapping. Changing `config/resource_limits/` needs the project owner's approval.

## "listens on *:11434"

Ollama accepts connections from other machines and has no authentication. In the Ollama app's
settings, turn off exposing Ollama to the network, or start the server with
`OLLAMA_HOST=127.0.0.1:11434`. Check first that no other machine or container depends on it.

## "has digest ..., expected ..."

The model behind the tag has changed. Pull the validated version again, or set the new digest in
`.env` and repeat the acceptance tests.

## Stop

`make down` stops the services and keeps their data. `docker compose down --volumes` deletes the data.

## Back up and restore the database

```bash
docker compose exec -T postgres pg_dump -U acprl -Fc acprl > acprl.dump
docker compose exec -T postgres pg_restore -U acprl -d acprl --clean --if-exists < acprl.dump
```
