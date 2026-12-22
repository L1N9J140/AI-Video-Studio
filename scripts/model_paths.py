"""Resolve all model roots declared by the active Comfy Desktop instance."""
import pathlib, os, sys, yaml
def roots():
    base=pathlib.Path(sys.argv[1]).resolve()
    configs=pathlib.Path.home()/'AppData/Roaming/Comfy Desktop/instance-model-paths'
    result=[base]
    for cfg in configs.glob('*.yaml'):
        if len(sys.argv)>2 and cfg.name!=sys.argv[2]:continue
        data=yaml.safe_load(cfg.read_text(encoding='utf-8-sig'))
        paths=[pathlib.Path(v['base_path']).resolve() for v in data.values() if 'base_path' in v]
        if base in paths:result.extend(paths)
    return list(dict.fromkeys(result))
def locate(key):
    paths=[r/key for r in roots()]
    return next((p for p in paths if p.is_file()),paths[0])
