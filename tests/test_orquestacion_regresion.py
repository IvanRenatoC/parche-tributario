#!/usr/bin/env python3
"""Regresión de permisos y compatibilidad de la orquestación. Sin datos reales."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('guard', ROOT/'.claude/hooks/aislar-cliente.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

class Regression(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.client = self.root/'clientes/parche'
        for p in ('clientes/parche/input/demo-fase1','clientes/parche/runs','clientes/parche/propuestas','clientes/parche/.claude/agents','clientes/otro','refs','.claude/agents','.claude/skills','.claude/hooks'):
            (self.root/p).mkdir(parents=True)
        (self.root/'.claude/settings.json').write_text('{}')
        (self.client/'input/demo-fase1/banco.csv').write_text('demo')
    def call(self, tool, args, cwd=None):
        return g.guard({'cwd':str(cwd or self.client),'tool_name':tool,'tool_input':args},self.root)
    def test_scoped_search(self):
        for tool in ('Glob','Grep'):
            for path in ('input','input/demo-fase1',str(self.client/'input')):
                self.assertIsNone(self.call(tool,{'path':path,'pattern':'banco*'}))
            self.assertIsNone(self.call(tool,{'pattern':'banco*'},self.client/'input'))
            self.assertIsNotNone(self.call(tool,{'pattern':'*'}))
            self.assertIsNotNone(self.call(tool,{'path':'..','pattern':'*'}))
            self.assertIsNotNone(self.call(tool,{'path':'../otro','pattern':'*'}))
    def test_read_only_config(self):
        self.assertIsNone(self.call('Read',{'file_path':'../../.claude/settings.json'}))
        self.assertIsNone(self.call('Glob',{'path':'../../.claude/agents','pattern':'*.md'}))
        for tool in ('Write','Edit'):
            self.assertIsNotNone(self.call(tool,{'file_path':'../../.claude/settings.json'}))
            self.assertIsNotNone(self.call(tool,{'file_path':'.claude/agents/test.md'}))
        self.assertIsNotNone(self.call('Read',{'file_path':'.claude/settings.local.json'}))
    def test_restrictions(self):
        for tool,args in [('WebSearch',{'query':'demo'}),('WebFetch',{'url':'https://example.com'}),('Bash',{}),('mcp__test__read',{}),('Read',{'file_path':'../otro/perfil.json'}),('Read',{'file_path':'~/.parche-tributario/perfil.json'}),('Write',{'file_path':'input/banco.csv'}),('Agent',{'subagent_type':'general-purpose'}),('Agent',{'subagent_type':'especialista'}),('Agent',{'subagent_type':'contador-auditor','run_in_background':True})]:
            self.assertIsNotNone(self.call(tool,args),(tool,args))
        self.assertIsNone(self.call('Agent',{'subagent_type':'contador-auditor'}))
    def test_links_and_secrets(self):
        (self.client/'input/link').symlink_to(self.root/'clientes/otro',target_is_directory=True)
        self.assertIsNotNone(self.call('Glob',{'path':'input','pattern':'**/*'}))
        self.assertIsNotNone(self.call('Read',{'file_path':'input/link/perfil.json'}))
        (self.client/'input/link').unlink()
        (self.client/'input/.env').write_text('ficticio')
        self.assertIsNotNone(self.call('Grep',{'path':'input','pattern':'ficticio'}))
    def test_configuration(self):
        settings=json.loads((ROOT/'.claude/settings.json').read_text())
        self.assertNotIn('MultiEdit',settings['permissions']['deny'])
        self.assertIn('Bash',settings['permissions']['deny'])
        self.assertFalse((ROOT/'.claude/agents/especialista.md').exists())
        launch=(ROOT/'scripts/iniciar_parche.py').read_text()
        self.assertIn("env['CLAUDE_CODE_DISABLE_BACKGROUND_TASKS']='1'",launch)
        self.assertIn("env['CLAUDE_CODE_DISABLE_FILE_MENTIONS']='1'",launch)
if __name__=='__main__': unittest.main(verbosity=2)
