#!/usr/bin/env python3
"""Pruebas deterministas sin API ni Claude. Ejecutar desde raíz con python3."""
import csv, importlib.util, json, subprocess, sys, tempfile, unittest
from decimal import Decimal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIX=ROOT/'tests/fixtures/contabilidad-demo'
def load_guard():
    spec=importlib.util.spec_from_file_location('parche_guard',ROOT/'.claude/hooks/aislar-cliente.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
class Registry(unittest.TestCase):
    def call(self,*a):
        p=subprocess.run([sys.executable,str(ROOT/'.claude/scripts/resolver.py'),'--raiz',str(ROOT),'--parser','interno','--json',*a],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr); return json.loads(p.stdout)
    def test_config(self): self.assertEqual(self.call('--validar')['errores'],[])
    def test_routing(self):
        cases={'conciliacion bancaria':'conciliacion-bancaria','f29':'preparacion-f29','cambio normativo':'actualizacion-normativa','crear api':'desarrollo-tecnologico','flujo de caja':'flujo-caja','cargar factura':'ingesta-documental','clasificar gasto':'clasificacion-contable','f22':'preparacion-f22'}
        for prompt,expected in cases.items():
            with self.subTest(prompt=prompt): self.assertIn(expected,[c['id'] for c in self.call('--texto',prompt)['candidatos']])
        self.assertEqual(self.call('--texto','poema sobre una montaña')['candidatos'],[])
    def test_agents(self):
        out=self.call('--texto','crear api'); ids=out['staff_a_activar']
        for sid in ids: self.assertTrue((ROOT/f'.claude/agents/{sid}.md').read_text().startswith(f'---\nname: {sid}\n'))
        for s in ('coordinador','planificador'): self.assertTrue((ROOT/f'.claude/agents/{s}.md').is_file())
        for s in ('ejecutar','proponer','entregar','revision-normativa','diagnostico'): self.assertTrue((ROOT/f'.claude/skills/{s}/SKILL.md').is_file())
class Guard(unittest.TestCase):
    def test_paths(self):
        g=load_guard()
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve(); c=root/'clientes/parche'; other=root/'clientes/otro'; (c/'input').mkdir(parents=True); (c/'runs').mkdir(); other.mkdir(parents=True); (root/'refs').mkdir()
            def call(t,i,cwd=c): return g.guard({'cwd':str(cwd),'tool_name':t,'tool_input':i},root)
            self.assertIsNone(call('Read',{'file_path':'input/demo.csv'})); self.assertIsNone(call('Read',{'file_path':'../../refs/INDEX.md'})); self.assertIsNone(call('Write',{'file_path':'runs/demo/brief.md'}))
            self.assertIsNotNone(call('Read',{'file_path':'../otro/privado.md'})); self.assertIsNotNone(call('Write',{'file_path':'input/demo.csv'})); self.assertIsNotNone(call('Write',{'file_path':'runs/demo/adjuntos/original.md'})); self.assertIsNotNone(call('Read',{'file_path':'/etc/passwd'})); self.assertIsNotNone(call('Read',{'file_path':'.env'})); self.assertIsNotNone(call('Bash',{'command':'cat ../otro/privado.md'})); self.assertIsNotNone(call('Glob',{'pattern':'**/*','path':'..'})); self.assertIsNotNone(call('WebSearch',{'query':'dato privado'})); self.assertIsNotNone(call('mcp__example__read',{})); self.assertIsNotNone(call('Read',{'file_path':'clientes/parche/perfil.json'},root)); self.assertIsNotNone(call('Write',{'file_path':'CLAUDE.md'},root)); self.assertIsNone(call('Write',{'file_path':'backend/main.py'},root)); self.assertIsNone(call('WebSearch',{'query':'norma pública'},root)); self.assertIsNotNone(call('Agent',{'subagent_type':'general-purpose'})); self.assertIsNone(call('Agent',{'subagent_type':'contador-auditor'})); self.assertIsNotNone(call('Agent',{'subagent_type':'contador-auditor','run_in_background':True}))
            (c/'input/link').symlink_to(other,target_is_directory=True); self.assertIsNotNone(call('Read',{'file_path':'input/link/privado.md'})); self.assertIsNotNone(call('Glob',{'pattern':'**/*','path':'input'}))
class AccountingFixture(unittest.TestCase):
    def test_fixture(self):
        def rows(name):
            with (FIX/name).open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
        docs=rows('documentos.csv'); bank=rows('banco.csv'); unique={}
        for d in docs:
            if d['id'] in unique: self.assertEqual(unique[d['id']],d)
            unique[d['id']]=d
        matched=[]; unmatched=[]; used=set()
        for b in bank:
            d=unique.get(b['referencia']); amt=Decimal(b['importe_clp'])
            if d and d['id'] not in used and amt==(Decimal(d['total_clp'])*(1 if d['tipo']=='factura_venta' else -1)):
                matched.append(b['id']+':'+d['id']); used.add(d['id'])
            else: unmatched.append(b['id'])
        flow=sum((Decimal(b['importe_clp']) for b in bank),Decimal(0))
        got={'documentos_unicos':len(unique),'duplicados':len(docs)-len(unique),'movimientos':len(bank),'coincidencias_propuestas':matched,'movimientos_sin_respaldo':unmatched,'documentos_sin_movimiento':sorted(set(unique)-used),'saldo_inicial_clp':100000,'flujo_neto_clp':int(flow),'saldo_final_clp':int(Decimal(100000)+flow)}
        expected=json.loads((FIX/'calculos-verificados.json').read_text()); expected.pop('estado'); self.assertEqual(got,expected)
class Privacy(unittest.TestCase):
    def test_gitignore(self):
        self.assertEqual(subprocess.run(['git','-C',str(ROOT),'check-ignore','-q','clientes/parche/perfil.json']).returncode,0)
        self.assertEqual(subprocess.check_output(['git','-C',str(ROOT),'ls-files','--','clientes/parche'],text=True).strip(),'')
if __name__=='__main__': unittest.main(verbosity=2)
