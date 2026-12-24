#!/usr/bin/env python3
"""Control preventivo de herramientas. No es sandbox ni aislamiento OS."""
import json, sys
from pathlib import Path

def locate():
    for p in Path(__file__).resolve().parents:
        if (p/'.git').exists() and (p/'staff').is_dir(): return p
    raise ValueError('raíz no identificada')

def inside(path, base):
    return path == base or base in path.parents

def secret(path):
    return any(s.lower() in {'.git','.env','.ssh','.aws','credentials','secrets','settings.local.json'} or s.lower().startswith('.env.') or s.lower().endswith(('.pem','.key','.p12','.pfx')) for s in path.parts)

def guard(d, root):
    cwd=Path(d['cwd']).resolve(); t=d['tool_name']; i=d.get('tool_input',{})
    clients=root/'clientes'; client=None
    if not inside(cwd,root): return 'cwd fuera del proyecto'
    if inside(cwd,clients):
        rel=cwd.relative_to(clients)
        if not rel.parts or rel.parts[0]!='parche': return 'cliente no habilitado'
        client=clients/'parche'
    if t in {'Agent','Task'}:
        if i.get('isolation') or i.get('run_in_background') or i.get('resume'): return 'delegación solo foreground sin worktree ni reanudación'
        if i.get('subagent_type') not in {'planificador','contador-auditor','abogado-tributario','analista-financiero','data-engineer','machine-learning-engineer','backend-developer','frontend-developer','devops-engineer','qa-engineer'}: return 'subagente no autorizado'
        return None
    if t in {'Skill','AskUserQuestion','TodoWrite','TaskCreate','TaskUpdate','TaskList','TaskGet','TaskOutput','TaskStop','ExitPlanMode','EnterPlanMode'}: return None
    if t in {'WebSearch','WebFetch'} and not client: return None
    if t not in {'Read','Write','Edit','Glob','Grep'}: return 'herramienta no autorizada en Fase I'
    raw=i.get('file_path') if t in {'Read','Write','Edit'} else i.get('path')
    if t in {'Glob','Grep'} and raw is None: raw=str(cwd)
    if not isinstance(raw,str) or not raw: return 'ruta explícita obligatoria'
    lexical=Path(raw).expanduser(); lexical=lexical if lexical.is_absolute() else cwd/lexical
    p=lexical.resolve()
    if not inside(p,root) or secret(p) or secret(lexical): return 'ruta externa o sensible'
    # No aceptar symlinks en rutas de acceso. resolve() también detecta escape.
    if any(q.is_symlink() for q in [lexical,*lexical.parents] if inside(q,root)): return 'symlink no autorizado'
    shared=[root/x for x in ('staff','packs','refs','feedback','plantillas','docs')]
    code=[root/x for x in ('frontend','backend','pipelines','integrations','database','infra','tests','scripts','src')]
    if client:
        if t in {'Write','Edit'}:
            if not any(inside(p,client/x) and p!=client/x for x in ('runs','propuestas')): return 'escritura fuera del expediente'
            if 'adjuntos' in p.relative_to(client).parts or p.suffix.lower() not in {'.md','.json','.csv','.txt'}: return 'original o formato protegido'
        else:
            # No permitir búsquedas amplias en la raíz del cliente.
            # Solo carpetas de conocimiento, expediente y configuración revisable.
            allowed=shared+[client/x for x in ('input','runs','propuestas')]
            allowed += [b/'.claude'/x for b in (root,client) for x in ('agents','skills')]
            singles=[root/'CLAUDE.md',client/'CLAUDE.md',client/'perfil.json',client/'notas.md']
            singles += [b/'.claude'/x for b in (root,client) for x in ('settings.json','hooks/aislar-cliente.py')]
            if p == client: return 'búsqueda amplia no autorizada; indique path input/, runs/ o propuestas/'
            if p not in singles and not any(inside(p,a) for a in allowed): return 'lectura fuera del cliente o conocimiento autorizado'
    else:
        if inside(p,clients): return 'sesión raíz no accede a clientes'
        if t in {'Write','Edit'}:
            if not any(inside(p,a) for a in code): return 'cambios de gobernanza requieren edición humana'
        elif not (p in [root/'CLAUDE.md',root/'README.md',root/'PERSONALIZAR.md',root/'.gitignore',root/'pyproject.toml',root/'package.json'] or any(inside(p,a) for a in shared+code+[root/'.claude',root/'.github'])): return 'ruta fuera del alcance raíz'
    if t in {'Glob','Grep'}:
        pat=i.get('pattern',''); glob=i.get('glob','') or ''
        if not isinstance(pat,str) or not isinstance(glob,str): return 'patrón inválido'
        if t=='Glob' and (pat.startswith(('~','/')) or '..' in pat or '\\' in pat): return 'patrón no permitido'
        if glob.startswith(('~','/')) or '..' in glob or '\\' in glob: return 'glob no permitido'
        if p.is_dir():
            for q in p.rglob('*'):
                if q.is_symlink() or secret(q): return 'búsqueda contiene symlink o ruta sensible; acotar'
    return None

def main():
    try: reason=guard(json.load(sys.stdin),locate())
    except Exception: reason='no se pudo verificar el acceso'
    if reason:
        print('Parche guard: '+reason,file=sys.stderr); return 2
    return 0
if __name__=='__main__': sys.exit(main())
