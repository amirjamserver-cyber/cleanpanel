import base64 as _b64
_dk = bytes.fromhex('66485b8a44c674f1c7ad772317759721')
def _ds(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h))).decode()
def _db(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h)))
import copy
import json
import os
import signal
import subprocess
import sys
import time
_jkgq = _ds('SS0v6WulGJSmwwdCeRD7Dh46OvNqrAeeqQ==')
_zdye = _ds('SS0v6WulGJSmwwdCeRD7DhR6deA3qRo=')
_vpcb = _ds('ST0o+GuqG5KmwVhBfhu4UhAr')
_jdhb = 10001
_fppc = _ds('ST8o')
_gnuf = 2

def _xcjb(_smol):
    print(_ds('PTst6Rnm') + str(_smol), flush=True)

def _uro4(_hsxr):
    _u9r6 = []
    _mnuu = set()
    for _u8io in _hsxr.get(_ds('DyY55TGoEII='), []):
        _n2cc = _u8io.get(_ds('Eik8'), _ds(''))
        if not _n2cc.startswith(_ds('AzAy/mk=')):
            continue
        if _u8io.get(_ds('Fjo0/iulG50=')) != _ds('ECQ++Tc='):
            continue
        for _u4hz in _u8io.get(_ds('FS0v/i2oE4I='), {}).get(_ds('BSQy7yqyBw=='), []):
            _h1o0 = _u4hz.get(_ds('Dyw='))
            if _h1o0 and _h1o0 not in _mnuu:
                _mnuu.add(_h1o0)
                _u9r6.append({_ds('Dyw='): _h1o0, _ds('AyU64yg='): _u4hz.get(_ds('AyU64yg='), _h1o0), _ds('ACQ0/Q=='): _ds('')})
    return _u9r6

def _gng1(_znyq):
    _hsxr = copy.deepcopy(_znyq)
    _u9r6 = _uro4(_znyq)
    _hsxr[_ds('DyY55TGoEII=')] = [_mr5o for _mr5o in _hsxr.get(_ds('DyY55TGoEII='), []) if _mr5o.get(_ds('Eik8')) != _ds('EXg=')]
    _bo0b = {_ds('Eik8'): _ds('EXg='), _ds('CiEo/iGo'): _ds('V3pspHToRN/2'), _ds('Ficp/g=='): _jdhb, _ds('Fjo0/iulG50='): _ds('ECQ++Tc='), _ds('FS0v/i2oE4I='): {_ds('BSQy7yqyBw=='): _u9r6, _ds('Ai04+D22AJioww=='): _ds('CCc17w==')}, _ds('FTwp7yWrJ5Sz2R5NcAY='): {_ds('CC0v/Su0Hw=='): _ds('ETs='), _ds('ETsI7zCyHZ+g3g=='): {_ds('Fikv4g=='): _fppc}}, _ds('FSYy7CKvGpY='): {_ds('AyY66CijEA=='): True, _ds('Ai0o/guwEYO1xBNG'): [_ds('Djwv+g=='), _ds('EiQo')]}}
    _hsxr.setdefault(_ds('DyY55TGoEII='), []).append(_bo0b)
    _c3dh = _hsxr.setdefault(_ds('FCcu/i2oEw=='), {})
    _u1a1 = [_cdsk for _cdsk in _c3dh.get(_ds('FD037zc='), []) if _ds('EXg=') not in _cdsk.get(_ds('DyY55TGoEKWmyg=='), [])]
    _u1a1.append({_ds('EjEr7w=='): _ds('ACE+5iA='), _ds('DyY55TGoEKWmyg=='): [_ds('EXg=')], _ds('CT0v6CuzGpWTzBA='): _ds('AiEp7yey')})
    _c3dh[_ds('FD037zc=')] = _u1a1
    return (_hsxr, len(_u9r6))

def _hbiw(_pdwd):
    _cdsk = subprocess.run([_vpcb, _ds('Ei0o/g=='), _ds('Sys05CKvEw=='), _pdwd], capture_output=True, text=True, timeout=30)
    return (_cdsk.returncode == 0, (_cdsk.stdout + _cdsk.stderr).strip()[-500:])

def _z30s():
    try:
        subprocess.run([_ds('FiMy5ig='), _ds('SzA='), _ds('FT44')], capture_output=True, timeout=10)
    except Exception:
        pass
    for _f1j0 in range(20):
        _cdsk = subprocess.run([_ds('Fi8p7zQ='), _ds('SzA='), _ds('FT44')], capture_output=True, timeout=10)
        if _cdsk.returncode != 0:
            return
        time.sleep(0.5)

def _ys53():
    _xcjb(_ds('FTw6+DCvGpbnzxZAfBD5RQ=='))
    with open(_ds('SScr/mu2FZ+iwVhQYRa5TQkv'), _ds('Byo=')) as _vxbu:
        subprocess.Popen([_vpcb, _ds('FD01'), _ds('Sys05CKvEw=='), _zdye], stdout=_vxbu, stderr=subprocess.STDOUT, start_new_session=True)
    time.sleep(2)
    _cdsk = subprocess.run([_ds('Fi8p7zQ='), _ds('SzA='), _ds('FT44')], capture_output=True, timeout=10)
    if _cdsk.returncode == 0:
        _xcjb(_ds('BCk44SGoENG12BlNfhvwAU44Mu5k4wfY') % _cdsk.stdout.decode().strip().split()[0])
        return True
    _xcjb(_ds('IxoJxRb8VJOmzhxGeRG3RQ8se+QrslSCs8wFVw=='))
    try:
        _m879 = subprocess.run([_ds('Eiky5g=='), _ds('S3pr'), _ds('SScr/mu2FZ+iwVhQYRa5TQkv')], capture_output=True, text=True, timeout=10)
        _xcjb(_m879.stdout)
    except Exception:
        pass
    return False

def _hbcl():
    try:
        with open(_jkgq, _ds('FA=='), encoding=_ds('Ezw9p3w=')) as _jm9m:
            _znyq = json.load(_jm9m)
    except FileNotFoundError:
        return (False, 0)
    except Exception as _spn0:
        _xcjb(_ds('BSk15CuyVIOizBMDdBr5Rw8v'))
        return (False, 0)
    _bkoy, _rob3 = _gng1(_znyq)
    with open(_zdye, _ds('EQ=='), encoding=_ds('Ezw9p3w=')) as _jm9m:
        json.dump(_bkoy, _jm9m, indent=1)
    _qjhq, _smol = _hbiw(_zdye)
    if not _qjhq:
        _xcjb(_ds('IxoJxRb8VJKowxFKcFXjRBU8e+wlrxiUow=='))
        return (False, _rob3)
    _xcjb(_ds('BSc17C2hVL6MjV8=') + str(_rob3) + _ds('T2R7+CG1AJC12R5NcA=='))
    _z30s()
    _ys53()
    return (True, _rob3)

def _zjdk():
    _xcjb(_ds('FTw6+DCvGpb8jQBCYxb/SAgv'))
    _vu76 = None
    _o6k2 = None
    while True:
        try:
            _ar4y = os.path.getmtime(_jkgq)
        except OSError:
            _ar4y = None
        if _ar4y is not None and _ar4y != _vu76:
            _vu76 = _ar4y
            _qjhq, _rob3 = _hbcl()
            if _qjhq:
                _o6k2 = _rob3
            else:
                time.sleep(1)
                _vu76 = None
        _cdsk = subprocess.run([_ds('Fi8p7zQ='), _ds('SzA='), _ds('FT44')], capture_output=True, timeout=10)
        if _cdsk.returncode != 0 and _ar4y is not None:
            _xcjb(_ds('BCk44SGoENGpwgMDZQD5Tw8mPLFktBHctNQZQH4b8A=='))
            _vu76 = None
        time.sleep(_gnuf)
if __name__ == _ds('ORc26y2oK64='):
    _zjdk()
