import base64 as _b64
_dk = bytes.fromhex('051fdfb045ee9bdfc59fccbb90251d09')
def _ds(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h))).decode()
def _db(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h)))
import base64 as _b64
_c3wz = bytes.fromhex(_ds('YyfvgHLcor3xrqnZpxYkb2QoutIm3a/t9KuugqETKT0='))

def _lof1(_udme):
    return bytes((_wjcd ^ _c3wz[_py63 % len(_c3wz)] for _py63, _wjcd in enumerate(_b64.b64decode(_udme)))).decode()

def _wgtg(_udme):
    return bytes((_wjcd ^ _c3wz[_py63 % len(_c3wz)] for _py63, _wjcd in enumerate(_b64.b64decode(_udme))))
import asyncio
import json
import os
import re
import socket
import time
import urllib.error
import urllib.request
from contextlib import asynccontextmanager
import uvicorn
import fastapi
from fastapi import FastAPI, Request, Response
_b9qr = _lof1(_ds('bleO93Pd7Zqd1Prto2oscEpwtIQhjdLrlu6GzOhkTSJ8RunG'))
_ci7h = _lof1(_ds('fEuV9jG205mUqIvs'))
_jbqk = 8891
_fymj = 10
_oo38 = 15
_ofgx = 10
_rsqp = 262144
_ytup = 131072
_vyiq = {}
_hivu = False
_hbl1 = re.compile(_lof1(_ds('b3Ko6HOq142d04/r43VTf0l7uIcMnPCri9OV2PtgXnk3bJT0Arvqm4rHutnIZFVOZGyR/TW0qey1raeC+E5tPmou68UwufmHkfyc7uRQcTBfJqeBCLfrr4fqhoP9d38ifCuUgwretLGW8q7dwGBnQUhtheoqp8+bqN208v1fWz19c6jyPYPtnA==')))
_c8a9 = {_lof1(_ds('aC3n03y9yJaHsK7y+HQgNA==')), _lof1(_ds('b1eW5Hy60JGD6v7w+lQtYWAm7p8OnqPi')), _lof1(_ds('aC3n03KXyJmHqID3+lQtZVxRmo0='))}

def _uf3s(_ujpp):
    print(_lof1(_ds('ai289j2D3uI=')) + str(_ujpp), flush=True)

def _es6b():
    global _LOGIN_RATE_LIMITED
    _hivu = False
    _zpws = os.environ.get(_lof1(_ds('dFqaiHaJqe+I67rK/0otbVdPt/YDmabi')), _lof1(_ds('')))
    if not _zpws:
        return None
    _axkj = json.dumps({_lof1(_ds('bFia8nOq+pqE+b+G')): _zpws}).encode()
    _x5uw = urllib.request.Request(_b9qr + _lof1(_ds('NC2a832DrZSH6rrr6G4lfWYmnYQ=')), data=_axkj, headers={_lof1(_ds('cC3n03KXyJmHqIDB+1dQZw==')): _lof1(_ds('aEee83yX8paA6rr0+G4sfWNsr4UOiabi'))}, method=_lof1(_ds('dFrn2D+ZpuI=')))
    try:
        with urllib.request.urlopen(_x5uw, timeout=10) as _d3p1:
            _xds2 = _d3p1.headers.get(_lof1(_ds('dC2K9zGJ0JqNz5j0+kIgNA==')), _lof1(_ds('')))
    except urllib.error.HTTPError as _rnfe:
        if _rnfe.code == 429:
            _hivu = True
        _uf3s(_lof1(_ds('bFia02qHqJONsIj691QsYGZrt58OpKq0ltO/hg==')) + str(_rnfe))
        return None
    except Exception as _rnfe:
        _uf3s(_lof1(_ds('bFia02qHqJONsIj691QsYGZrt58OpKq0ltO/hg==')) + str(_rnfe))
        return None
    for _zxu5 in _xds2.split(_lof1(_ds('cmjijQ=='))):
        _zxu5 = _zxu5.strip()
        if _zxu5.startswith(_lof1(_ds('aCye8mqE0IaR+PGG'))):
            return _zxu5
    return _xds2.split(_lof1(_ds('cmjijQ==')))[0] if _xds2 else None

def _q47k(_weep):
    _x5uw = urllib.request.Request(_b9qr + _lof1(_ds('NC2a832DrbqEz77t/WQgNA==')), headers={_lof1(_ds('cC3n1H2t8pA=')): _weep})
    with urllib.request.urlopen(_x5uw, timeout=10) as _d3p1:
        _qaq3 = json.load(_d3p1)
    return _qaq3.get(_lof1(_ds('b0eS6HO60uI=')), [])

def _lp52(_qzyv):
    _otxc = {}
    for _xqli in _qzyv:
        _xzoc = _xqli.get(_lof1(_ds('b0eK0mqZpuI=')))
        if not _xzoc:
            continue
        _lkn3 = float(_xqli.get(_lof1(_ds('b0eS6GqWrZWG6rr4/WQgNA=='))) or 0)
        _xbws = _vyiq.get(_xzoc)
        if _xbws is not None and _xbws[_lof1(_ds('b0eS6GqWrZWG6rr4/WQgNA=='))] > _lkn3:
            _lkn3 = _xbws[_lof1(_ds('b0eS6GqWrZWG6rr4/WQgNA=='))]
        _otxc[_xzoc] = {_lof1(_ds('aEiS932E/pA=')): bool(_xqli.get(_lof1(_ds('a0jr5G69qZCD6PGG')))) and _xqli.get(_lof1(_ds('bCyO5HKUyIY='))) == _lof1(_ds('aEiS932E/pA=')), _lof1(_ds('aVi01n2EzO+A+q7v+ldcNA==')): float(_xqli.get(_lof1(_ds('b1jn926Hqe+Dz/yG'))) or 0), _lof1(_ds('b0eS6GqWrZWG6rr4/WQgNA==')): _lkn3, _lof1(_ds('a0e4832E1JCE0oj8/lIgNA==')): float(_xqli.get(_lof1(_ds('a0e4832E1IyJ0Lru'))) or 0)}
    _vyiq.clear()
    _vyiq.update(_otxc)

def _fwn8(_xzoc):
    _ppsh = _vyiq.get(_xzoc)
    if _ppsh is None or not _ppsh[_lof1(_ds('aEiS932E/pA='))]:
        return False
    _zfl8 = _ppsh[_lof1(_ds('a0e4832E1JCE0oj8/lIgNA=='))]
    if _zfl8 and _zfl8 < time.time():
        return False
    _afpl = _ppsh[_lof1(_ds('aVi01n2EzO+A+q7v+ldcNA=='))]
    if _afpl and _ppsh[_lof1(_ds('b0eS6GqWrZWG6rr4/WQgNA=='))] >= _afpl * 1000000000.0:
        return False
    return True

def _jvp9(_xzoc, _cdzc):
    _ppsh = _vyiq.get(_xzoc)
    if _ppsh is not None:
        _ppsh[_lof1(_ds('b0eS6GqWrZWG6rr4/WQgNA=='))] += _cdzc

async def _int4():
    _weep = None
    while True:
        _qqkn = _fymj
        try:
            if _weep is None:
                _weep = await asyncio.to_thread(_es6b)
                if _weep:
                    _uf3s(_lof1(_ds('bFia02qHqJONsIj691QsYGAmlo0=')))
                elif _hivu:
                    _qqkn = 180
                    _uf3s(_lof1(_ds('bFia02qHqJONsIj691QsYF9rt9kMis2sgrCV1P5dfz5rUqrYDN39jKPmvd3ZZy4wTyer8zXb/oY=')))
                else:
                    _qqkn = 30
                    _uf3s(_lof1(_ds('bFia02qHqJONsIj691QsYGZrt58OpKq0lv2/wfpCe302cJTED7rPjqDYmPfdZFg0')))
            if _weep is not None:
                _qzyv = None
                try:
                    _qzyv = await asyncio.to_thread(_q47k, _weep)
                except urllib.error.HTTPError as _rnfe:
                    if _rnfe.code == 401:
                        _weep = None
                        _uf3s(_lof1(_ds('bFia02qHqJOEz77u/W5yfWBvs8oVp/OvhM/416BjTX1ybL7GCbbLjqDYn+zKdG9/XEa4+2qj7pA=')))
                    else:
                        _uf3s(_lof1(_ds('b0eS6HO615OD+b7v+W5pYGZrt58OpKq0ltO/8eZce1ltaOKN')) + str(_rnfe.code))
                except Exception as _rnfe:
                    _uf3s(_lof1(_ds('b0eS6HO615OD+b7v+W5pYGZrt58OpKq0ltO/hg==')) + str(_rnfe))
                if _qzyv is not None:
                    _lp52(_qzyv)
                    _uf3s(_lof1(_ds('b0eS6HO615OE+b75/UREcWNRp8kjmvzi')) + str(len(_vyiq)) + _lof1(_ds('N1iS5G6t9pCD6PGG')))
        except Exception as _rnfe:
            _uf3s(_lof1(_ds('bHKK5XO9yIaCqOP++1RcfGZFs8oLgeuphNSK0w==')) + str(_rnfe))
        await asyncio.sleep(_qqkn)

def _k9e0(_bipr):
    return os.environ.get(_lof1(_ds('dHSah3SW+q6O7IiI5kpYRl15r/oEov+RiKaF6w=='))) or _bipr.headers.get(_lof1(_ds('bljn8nKZpuI=')), _lof1(_ds('')))

def _ukk0(_tnnl, _l8lt):

    def _btzn(_r1al):
        _xzoc = _r1al.group(1)
        _rxsu = _r1al.group(2)
        return _lof1(_ds('b3Ko6HOq142d042G')) + str(_xzoc) + _lof1(_ds('cF7ijQ==')) + str(_l8lt) + _lof1(_ds('cnWN9zSmrZCN+bbt+1dQO2N7hYQgtMGpjc/51f1nfzE1b7LBC4Opmpz2pffaQn9gSEbq/3Ogz5G05v3V6nZuNA==')) + str(_l8lt) + _lof1(_ds('NnGe5HKX9Yid0Kbu6GQgNA==')) + str(_xzoc) + _lof1(_ds('NnGS032A7OI=')) + str(_l8lt) + _lof1(_ds('NnKG8zWH0JuE+Yjw+lBcNA==')) + str(_rxsu)
    return _hbl1.sub(_btzn, _tnnl)

def _r3oh(_k5qf, _kt92, _cjsq, _axkj):
    _x5uw = urllib.request.Request(_kt92, data=_axkj if _axkj else None, headers=_cjsq, method=_k5qf)
    try:
        with urllib.request.urlopen(_x5uw, timeout=60) as _d3p1:
            return (_d3p1.status, dict(_d3p1.headers.items()), _d3p1.read())
    except urllib.error.HTTPError as _rnfe:
        return (_rnfe.code, dict(_rnfe.headers.items()), _rnfe.read())
    except Exception:
        return (None, {}, _wgtg(_ds('')))

async def _fpy1(_bipr, _rzax):
    if _rzax == _lof1(_ds('NCy88g==')) or _rzax.startswith(_lof1(_ds('NCy88jGvpuI='))):
        return Response(content=_lof1(_ds('aXLn9zCX/pqH6YT/')), status_code=404)
    _kt92 = _lof1(_ds('bleO93Pd7Zqd3vGG')) + str(_ci7h) + _lof1(_ds('cnjijQ==')) + str(_jbqk) + str(_rzax)
    if _bipr.url.query:
        _kt92 += _lof1(_ds('fWjijQ==')) + _bipr.url.query
    _axkj = await _bipr.body()
    _b5lw = {_li1d: _ia66 for _li1d, _ia66 in _bipr.headers.items() if _li1d.lower() not in (_lof1(_ds('bljn8nKZpuI=')), _lof1(_ds('aC3n03y9yJaHsK7y+HQgNA==')), _lof1(_ds('aC3n03KXyJmHqID3+lQtZVxRmo0=')), _lof1(_ds('b1eW5Hy60JGD6v7w+lQtYWAm7p8OnqPi')))}
    _ltiu, _cjsq, _r5iy = await asyncio.to_thread(_r3oh, _bipr.method, _kt92, _b5lw, _axkj)
    if _ltiu is None:
        return Response(content=_lof1(_ds('b0ee8nKU1JCA6Yfz/lQtY1xrt58OpPe2jen4hg==')), status_code=502)
    _hfgc = _cjsq.get(_lof1(_ds('cC3n03KXyJmHqIDB+1dQZw==')), _lof1(_ds(''))).lower()
    if _r5iy and (_hfgc.startswith(_lof1(_ds('b1iK+3Lcr+I='))) or _lof1(_ds('bnGS1Hy/puI=')) in _hfgc or _lof1(_ds('bnKa9W6E0JaE+a7j/lIgNA==')) in _hfgc):
        try:
            _tnnl = _r5iy.decode(_lof1(_ds('b0eO5TGA8OI=')))
            _a9s4 = _ukk0(_tnnl, _k9e0(_bipr))
            if _a9s4 != _tnnl:
                _r5iy = _a9s4.encode(_lof1(_ds('b0eO5TGA8OI=')))
        except Exception:
            pass
    _p1pl = {_li1d: _ia66 for _li1d, _ia66 in _cjsq.items() if _li1d.lower() not in _c8a9}
    _p1pl[_lof1(_ds('cC3n03KXyJmHqIDJ+lQtZVxRmo0='))] = str(len(_r5iy))
    return Response(content=_r5iy, status_code=_ltiu, headers=_p1pl)

def _ot8p(_qaq3):
    if len(_qaq3) < 24:
        raise ValueError(_lof1(_ds('aC24+Hy96ZOEz6ry/Ud+Z19vs9kJpPeqkO6giuldVWQ1K+nH')))
    _irg3 = _qaq3[17]
    _bjge = 18 + _irg3
    if _bjge + 4 > len(_qaq3):
        raise ValueError(_lof1(_ds('b1eW+Hy90JSHsL7/6RNuZ2F77soLiabi')))
    _luka = _qaq3[_bjge]
    _bjge += 1
    _t9rx = int.from_bytes(_qaq3[_bjge:_bjge + 2], _lof1(_ds('aHK05g==')))
    _bjge += 2
    _mdsw = _qaq3[_bjge]
    _bjge += 1
    if _mdsw == 1:
        if _bjge + 4 > len(_qaq3):
            raise ValueError(_lof1(_ds('b1eW+Hy90JSHsL7/6RFyWlxw74IPtOO0hM/4wv1kIDQ=')))
        _c3qz = socket.inet_ntoa(_qaq3[_bjge:_bjge + 4])
        _bjge += 4
    elif _mdsw == 2:
        if _bjge + 1 > len(_qaq3):
            raise ValueError(_lof1(_ds('b1eW+Hy90JSHsL7/6RN+fWB7t58OmvOsg7CZ1v5dbjQ=')))
        _iut3 = _qaq3[_bjge]
        _bjge += 1
        if _bjge + _iut3 > len(_qaq3):
            raise ValueError(_lof1(_ds('b1eW+Hy90JSHsL7/6RN+fWB7t58Oiabi')))
        _c3qz = _qaq3[_bjge:_bjge + _iut3].decode()
        _bjge += _iut3
    elif _mdsw == 3:
        if _bjge + 16 > len(_qaq3):
            raise ValueError(_lof1(_ds('b1eW+Hy90JSHsL7/6RFyWlxw54IPtOO0hM/4wv1kIDQ=')))
        _c3qz = socket.inet_ntop(socket.AF_INET6, _qaq3[_bjge:_bjge + 16])
        _bjge += 16
    else:
        raise ValueError(_lof1(_ds('b0jr6ny9rbyN/eP8+hN+fmZ8r9wfp+PqhOn50w==')) + str(_mdsw))
    return (_luka, _c3qz, _t9rx, _qaq3[_bjge:])

async def _cvo4(_g6lg, _od1j, _xzoc):
    try:
        while True:
            if not _fwn8(_xzoc):
                try:
                    await _g6lg.close(code=1008)
                except Exception:
                    pass
                return
            _ujpp = await _g6lg.receive()
            if _ujpp[_lof1(_ds('b1e082qJpuI='))] == _lof1(_ds('by2K4XOtrZaCz77v6ER+e18mr4UOnsGzgPr0hg==')):
                return
            _qaq3 = _ujpp.get(_lof1(_ds('aHG092qE0uI=')))
            if _qaq3 is None and _ujpp.get(_lof1(_ds('b1iK+3KZpuI='))) is not None:
                _qaq3 = _ujpp[_lof1(_ds('b1iK+3KZpuI='))].encode()
            if not _qaq3:
                continue
            _od1j.write(_qaq3)
            if _od1j.transport.get_write_buffer_size() > _ytup:
                await _od1j.drain()
            _jvp9(_xzoc, len(_qaq3))
    except asyncio.CancelledError:
        raise
    except Exception:
        return

async def _zdnx(_sa5x, _g6lg, _xzoc):
    _esjd = True
    try:
        while True:
            if not _fwn8(_xzoc):
                try:
                    await _g6lg.close(code=1008)
                except Exception:
                    pass
                return
            _qaq3 = await _sa5x.read(_rsqp)
            if not _qaq3:
                return
            _jvp9(_xzoc, len(_qaq3))
            if _esjd:
                await _g6lg.send_bytes(_wgtg(_ds('Ll6ejQ==')) + _qaq3)
                _esjd = False
            else:
                await _g6lg.send_bytes(_qaq3)
    except asyncio.CancelledError:
        raise
    except Exception:
        return

@asynccontextmanager
async def _h7da(_uzw8):
    _sm3d = asyncio.create_task(_int4())
    _uf3s(_lof1(_ds('ay2a92qE+pSG7ePu/hNUflxRnYQM1ta4hOmjzfpNNiY1b7bdCKrPk6bmh/DKdFVzXEa8032g/ZO2y6iNoRYleGto4o0=')))
    yield
    _sm3d.cancel()
_uzw8 = FastAPI(lifespan=_h7da)

@_uzw8.get(_lof1(_ds('NC246G6HqbmC6PGG')))
async def _njrn():
    return {_lof1(_ds('aS2sjQ==')): True}

async def _uvnx(_hrej, **_x8pn):
    _xzoc = _hrej.path_params.get(_lof1(_ds('b0eK0mqZpuI=')), _lof1(_ds('')))
    await _hrej.accept()
    if not _fwn8(_xzoc):
        await _hrej.close(code=1008)
        return
    try:
        try:
            _y2pq = await asyncio.wait_for(_hrej.receive(), timeout=_oo38)
        except asyncio.TimeoutError:
            await _hrej.close(code=1008)
            return
        if _y2pq[_lof1(_ds('b1e082qJpuI='))] != _lof1(_ds('by2K4XOtrZaCz77v6EdYZ2Emp58Inqvi')):
            await _hrej.close(code=1008)
            return
        _qaq3 = _y2pq.get(_lof1(_ds('aHG092qE0uI=')))
        if _qaq3 is None and _y2pq.get(_lof1(_ds('b1iK+3KZpuI='))) is not None:
            _qaq3 = _y2pq[_lof1(_ds('b1iK+3KZpuI='))].encode()
        if not _qaq3:
            await _hrej.close(code=1008)
            return
        try:
            _luka, _c3qz, _t9rx, _dpgr = _ot8p(_qaq3)
        except ValueError as _rnfe:
            _uf3s(_lof1(_ds('aHKa5zCW/rGL7LaL6RNuZ2F77soLmvOyhM+dyOlSIDQ=')) + str(_xzoc) + _lof1(_ds('cnaejQ==')) + str(_rnfe))
            await _hrej.close(code=1008)
            return
        if _luka != 1:
            await _hrej.close(code=1008)
            return
        try:
            _sa5x, _od1j = await asyncio.wait_for(asyncio.open_connection(_c3qz, _t9rx), timeout=_ofgx)
        except Exception as _rnfe:
            _uf3s(_lof1(_ds('d1qS2TCX0JqN+YT4+Wl5YFxRhoI=')) + str(_c3qz) + _lof1(_ds('cnjijQ==')) + str(_t9rx) + _lof1(_ds('N1iG5H2HqZCDqZvz')) + str(_rnfe))
            await _hrej.close(code=1011)
            return
        try:
            _lo9i = _od1j.transport.get_extra_info(_lof1(_ds('bC3n4n2tyLk=')))
            if _lo9i is not None:
                _lo9i.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except Exception:
            pass
        if _dpgr:
            _od1j.write(_dpgr)
        _uf3s(_lof1(_ds('d3Sogzys15M=')) + str(_xzoc) + _lof1(_ds('N1zu/TCZpuI=')) + str(_c3qz) + _lof1(_ds('cnjijQ==')) + str(_t9rx))
        _gd4x = asyncio.create_task(_cvo4(_hrej, _od1j, _xzoc))
        _pe6k = asyncio.create_task(_zdnx(_sa5x, _hrej, _xzoc))
        try:
            _y6s2, _o0k3 = await asyncio.wait({_gd4x, _pe6k}, return_when=asyncio.FIRST_COMPLETED)
            for _oprn in _o0k3:
                _oprn.cancel()
        finally:
            try:
                _od1j.close()
                await _od1j.wait_closed()
            except Exception:
                pass
    except Exception as _rnfe:
        _uf3s(_lof1(_ds('byyR432X2JmDsJz4/UBQZ19sq4ULmvOyjfqg0w==')) + str(_xzoc) + _lof1(_ds('cnaejQ==')) + str(_rnfe))
    finally:
        try:
            await _hrej.close()
        except Exception:
            pass
getattr(_uzw8.router, _lof1(_ds('aEiO5z2q+pCA+rby+W56Z1xQhdsO2qrvg+jxhg==')))(_lof1(_ds('NCy88jGq6rqH6a7//EIgNA==')), _uvnx)

@_uzw8.api_route(_lof1(_ds('NGjijQ==')), methods=[_lof1(_ds('cy+K3Q==')), _lof1(_ds('dFrn2D+ZpuI=')), _lof1(_ds('dFmK3Q==')), _lof1(_ds('dFqa3Xev8OI=')), _lof1(_ds('c1qKm3aGzKo=')), _lof1(_ds('dlqKynaZpuI=')), _lof1(_ds('cS6e3XWJrbOM3vGG'))])
async def _rgk1(_bipr: Request):
    return await _fpy1(_bipr, _lof1(_ds('NGjijQ==')))

@_uzw8.api_route(_lof1(_ds('NCys5XKHqZeJ0OP8/hNpPV9Rt9kJp87i')), methods=[_lof1(_ds('cy+K3Q==')), _lof1(_ds('dFrn2D+ZpuI=')), _lof1(_ds('dFmK3Q==')), _lof1(_ds('dFqa3Xev8OI=')), _lof1(_ds('c1qKm3aGzKo=')), _lof1(_ds('dlqKynaZpuI=')), _lof1(_ds('cS6e3XWJrbOM3vGG'))])
async def _wkcb(_bipr: Request):
    return await _fpy1(_bipr, _bipr.url.path)
if __name__ == _lof1(_ds('dS7n1m6H8pmJ0o2G')):
    uvicorn.run(_uzw8, host=_lof1(_ds('fFzq8zG205mU6PGG')), port=int(os.environ.get(_lof1(_ds('dFrn1z+ZpuI=')), _lof1(_ds('clud+zSZpuI=')))), log_level=_lof1(_ds('bkjr5XyvpuI=')), ws_per_message_deflate=False, workers=1)
