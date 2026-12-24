#!/usr/bin/env python3
"""Inicializa el expediente privado o ejecuta la CLI con configuración acotada."""
import argparse, json, os, shutil, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; CLIENT=ROOT/'clientes/parche'
def git(*args): return subprocess.run(['git','-C',str(ROOT),*args],capture_output=True,text=True)
def inside(p,b): return p==b or b in p.parents
def safe(p):
    if not inside(p.resolve(),ROOT) or any(q.is_symlink() for q in [p,*p.parents] if inside(q,ROOT)):
        raise SystemExit('Ruta insegura: '+str(p))
def put(p,data,refresh=False):
    safe(p)
    if p.exists():
        if not p.is_file(): raise SystemExit('Conflicto: '+str(p))
        if p.read_bytes()==data: return
        if not refresh: raise SystemExit('Archivo local distinto; revisar antes de cambiar: '+str(p))
    p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(data)
def check_private():
    safe(CLIENT)
    if git('ls-files','--','clientes/parche').stdout.strip(): raise SystemExit('Hay datos del cliente rastreados por Git. Detener y revisar historial.')
    if git('check-ignore','-q','--','clientes/parche/perfil.json').returncode: raise SystemExit('Falta exclusión Git de clientes/parche.')
def main():
    p=argparse.ArgumentParser(description=__doc__); g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--init',action='store_true'); g.add_argument('--demo',action='store_true'); g.add_argument('--launch',action='store_true'); g.add_argument('--launch-dev',action='store_true')
    p.add_argument('--refresh-config',action='store_true',help='reemplaza solo configuración local gestionada, no perfil ni expedientes')
    a=p.parse_args(); check_private()
    if a.refresh_config and not a.init: raise SystemExit('--refresh-config requiere --init')
    if a.init:
        for n in ('input','runs','propuestas'):
            target=CLIENT/n; safe(target); target.mkdir(parents=True,exist_ok=True)
        for src,name in [(ROOT/'docs/cliente-parche/CLAUDE.template.md','CLAUDE.md'),(ROOT/'docs/cliente-parche/perfil.template.json','perfil.json')]:
            dest=CLIENT/name; safe(dest)
            if not dest.exists(): put(dest,src.read_bytes())
        if not (CLIENT/'notas.md').exists(): put(CLIENT/'notas.md',b'# Notas privadas de Parche\n')
        config=[ROOT/'.claude/settings.json',ROOT/'.claude/hooks/aislar-cliente.py']
        config+=sorted((ROOT/'.claude/agents').glob('*.md'))+sorted((ROOT/'.claude/skills').glob('*/SKILL.md'))
        for src in config:
            safe(src); put(CLIENT/src.relative_to(ROOT),src.read_bytes(),a.refresh_config)
        put(CLIENT/'.mcp-empty.json',b'{"mcpServers":{}}\n')
        print('Expediente local inicializado; no se versiona. Mantenga perfil.json como plantilla para pruebas.'); return
    if a.demo:
        src=ROOT/'tests/fixtures/contabilidad-demo'; target=CLIENT/'input/demo-fase1'
        if not (CLIENT/'perfil.json').is_file() or not src.is_dir(): raise SystemExit('Ejecute --init e instale paso 7 primero.')
        for f in sorted(src.iterdir()):
            safe(f); put(target/f.name,f.read_bytes())
        print('Material ficticio copiado a input/demo-fase1.'); return
    if not shutil.which('claude'): raise SystemExit('No se encontró CLI claude. Instálela/autentíquela y compruebe claude --version.')
    work=ROOT if a.launch_dev else CLIENT
    if not a.launch_dev:
        if not (CLIENT/'perfil.json').is_file(): raise SystemExit('Ejecute --init primero.')
        for f in [ROOT/'.claude/settings.json',ROOT/'.claude/hooks/aislar-cliente.py',*sorted((ROOT/'.claude/agents').glob('*.md')),*sorted((ROOT/'.claude/skills').glob('*/SKILL.md'))]:
            dest=CLIENT/f.relative_to(ROOT); safe(dest)
            if not dest.is_file() or dest.read_bytes()!=f.read_bytes(): raise SystemExit('Configuración local desactualizada: --init --refresh-config')
        # Rechazar agentes locales sobrantes, incluso si el resto está sincronizado.
        expected={p.name for p in (ROOT/'.claude/agents').glob('*.md')}
        actual={p.name for p in (CLIENT/'.claude/agents').glob('*.md')}
        if actual!=expected: raise SystemExit('Agentes locales distintos de la raíz; revisar archivos sobrantes o faltantes.')
        # La ficha privada real no debe entrar al proveedor del modelo en Fase I.
        profile=json.loads((CLIENT/'perfil.json').read_text())
        baseline=json.loads((ROOT/'docs/cliente-parche/perfil.template.json').read_text())
        if profile!=baseline: raise SystemExit('Perfil contiene cambios privados. Fase I usa perfil de plantilla; mantenga datos reales en ficha separada fuera del contexto. No lanzar hasta revisión de política.')
        extra=[x for x in (CLIENT/'input').iterdir() if x.name!='demo-fase1']
        if extra: raise SystemExit('Fase I: input solo admite demo-fase1. Retire archivos no ficticios antes de lanzar.')
        demo=CLIENT/'input/demo-fase1'; src=ROOT/'tests/fixtures/contabilidad-demo'
        if demo.exists():
            safe(demo)
            if {f.name for f in demo.iterdir()}!={f.name for f in src.iterdir()}: raise SystemExit('Demo alterada; revisar antes de lanzar.')
            for f in demo.iterdir():
                safe(f)
                if not f.is_file() or f.read_bytes()!=(src/f.name).read_bytes(): raise SystemExit('Demo alterada; revisar antes de lanzar.')
    print('Solo datos sintéticos. No utilizar @ para material privado; no omitir permisos. Bash bloqueado: humano ejecuta comandos.')
    cmd=['claude','--agent','coordinador','--setting-sources','project','--permission-mode','default','--strict-mcp-config','--mcp-config','{"mcpServers":{}}']
    env=os.environ.copy()
    env['CLAUDE_CODE_DISABLE_BACKGROUND_TASKS']='1'
    env['CLAUDE_CODE_DISABLE_FILE_MENTIONS']='1'
    raise SystemExit(subprocess.call(cmd,cwd=work,env=env))
if __name__=='__main__': main()
