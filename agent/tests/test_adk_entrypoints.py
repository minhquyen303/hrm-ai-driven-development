"""Local ADK CLI/Web entrypoint verification; no model requests."""
import json
import os
from pathlib import Path
import socket
import subprocess
import time
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[2]
ADK=ROOT / 'agent/.venv/Scripts/adk.exe'


def test_adk_run_entrypoint():
    result=subprocess.run([str(ADK),'run','agent','--in_memory','--log_level','error'],
        input='exit\n',capture_output=True,text=True,encoding='utf-8',errors='replace',
        cwd=ROOT,timeout=45)
    assert result.returncode==0, 'adk run startup failed (no raw logs exposed)'
    assert 'Running agent sdlc_agent_mvp' in result.stdout


def test_adk_web_entrypoint():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    process=subprocess.Popen([str(ADK),'web','agent','--host','127.0.0.1',
        '--port',str(port),'--no-reload','--no_use_local_storage',
        '--max_llm_calls','1','--log_level','error'],cwd=ROOT,
        stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        base=f'http://127.0.0.1:{port}'
        deadline=time.monotonic()+45
        while True:
            assert process.poll() is None, 'ADK web exited during startup'
            try:
                with urlopen(base+'/list-apps',timeout=1) as r:
                    apps=json.load(r)
                break
            except OSError:
                assert time.monotonic()<deadline, 'ADK web startup deadline exceeded'
                time.sleep(0.25)
        assert 'agent' in apps
        with urlopen(base+'/apps/agent/app-info',timeout=10) as r:
            info=json.load(r)
        assert info['rootAgentName']=='sdlc_agent_mvp'
        with urlopen(base+'/',timeout=10) as r:
            assert r.status==200
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
        assert process.poll() is not None

