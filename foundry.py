import argparse
import hashlib
import json
import shutil
import subprocess
import re
from pathlib import Path
from source import market, mesh
from source.collision import profiles
from tools.rights import write_pack, check_record

index = Path('catalog/assets.json')
prefix = 'cinderfair.'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def generate(check):
    records = {}
    verified = json.loads(Path('catalog/tested.json').read_text()) if Path('catalog/tested.json').exists() else {}
    for fn,(category,title,tags) in market.items.items():
        name = fn.__name__
        fn()
        data,(lo,hi),count = mesh.export(name)
        path = Path('portable',name+'.glb')
        if check:
            if path.read_bytes()!=data:
                raise ValueError(f'stale file {path}')
        elif not path.exists() or path.read_bytes()!=data:
            path.write_bytes(data)
        points = {'handcart':{'cargo':[0,.53,0]},'counter':{'surface':[0,.94,0]},'crate':{'surface':[0,.70,0]},
                  'fence':{'left':[-1,0,0],'right':[1,0,0]},
                  'lantern':{'handle':[0,.71,0]}}.get(name,{})
        sha = digest(data)
        records[prefix+name] = dict(name=title,description=title+' for a medieval market.',
            category=category,subcategory=name,tags=tags.split(),style='stylized-low-poly',
            theme=['medieval','fantasy'],version='0.1.1' if name=='fence' else '0.1.0',license='CC0-1.0',
            provenance='Sentralis Labs / original procedural pilot, AI-assisted',
            source='source/market.py#'+name,file=path.as_posix(),preview='previews/'+name+'.png',
            sha256=sha,dimensions_m=[round(b-a,5) for a,b in zip(lo,hi)],bounds_m=[lo,hi],
            scale_m=1,pivot='ground',triangles=count,texture=None,material='matte vertex RGB',
            collision='static-boxes' if profiles[name] else 'none',
            collision_boxes_m=profiles[name],
            animation=None,rig=None,sockets_m=points,dependencies=[],targets=['godot-3d','roblox'],
            tested=verified.get(sha,[]),validation='geometry')
        if not check:
            from tools.validate import model
            model(records[prefix+name])
    output = json.dumps(records,indent=2,sort_keys=True)+'\n'
    if check:
        if index.read_text()!=output:
            raise ValueError('stale catalog')
        if set(Path('portable').glob('*.glb'))!={Path(v['file']) for v in records.values()}:
            raise ValueError('unregistered GLB')
    else:
        index.write_text(output,encoding='utf8')


def catalog():
    """Load the market and collection indexes once, never individual files."""
    db = json.loads(index.read_text())
    from tools.inventory import COLLECTIONS
    for filename, _version in COLLECTIONS.values():
        if filename == index.name:
            continue
        path = index.with_name(filename)
        if not path.exists():
            continue
        records = json.loads(path.read_text())
        if db.keys() & records.keys():
            raise ValueError(f"Duplicate asset ID in {path}")
        db.update(records)
    return db


def resolve(db, ids):
    done,active=set(),set()
    def visit(key):
        if key in active or key not in db:
            raise ValueError('cycle or missing ID '+key)
        if key not in done:
            active.add(key)
            for dep in db[key]['dependencies']:
                yield from visit(dep)
            active.remove(key)
            done.add(key)
            yield key
    for key in ids:
        yield from visit(key)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['build','check','search','pack'])
    p.add_argument('terms',nargs='*')
    p.add_argument('--category')
    p.add_argument('--tested')
    p.add_argument('--limit',type=int,default=8)
    p.add_argument('--out',type=Path,default=Path('build/selection'))
    p.add_argument('--base',help='trusted Git revision for incremental checks')
    a=p.parse_args()
    if a.action=='build':
        generate(False)
    else:
        db=catalog()
        if a.action=='check':
            from tools.validate import validate
            generate(True)
            list(resolve(db,db))
            validate(json.loads(index.read_text()),a.base)
            for key, record in db.items():
                check_record(key, record)
                if key.startswith(prefix):
                    continue
                data = Path(record['file']).read_bytes()
                if digest(data) != record['sha256'] or record['license'] != 'CC0-1.0':
                    raise ValueError(key)
        elif a.action=='search':
            for key,v in db.items():
                if a.limit<=0:
                    break
                words=' '.join([key,v['name'],v['category'],v['style'],*v['tags'],*v['theme']]).lower()
                if (not a.category or a.category==v['category']) and (not a.tested or a.tested in v['tested']) and all(t.lower() in words for t in a.terms):
                    print(key,v.get('triangles','32px'),v['name'])
                    a.limit-=1
        else:
            selection={k:db[k] for k in resolve(db,a.terms)}
            if not selection or a.out.exists():
                p.error('supply IDs and a new output directory')
            for v in selection.values():
                path=Path(v['file'])
                if not re.fullmatch(r'portable/(?:[a-z0-9_-]+[.]glb|(?:wayfinding|hearthmarks|guild|starvault|burrowfolk|saltmarsh|deepvault|castleward|bitgarden|runeplate|nightbloom|ironworks|stonecourt|tideglass|winterkeep|glasshouse|ridgefold|posthorn|orbitglass|cairnview|shellbay|seedplot|craftfolk|boughbell|brookcast|russetrow|loomfloor|orehaul|darkchain|hedgefield|cityway|grottofen|civicdesk|taluspass|atollight|dunewick|hourspring|rimeveil|finknot|pennquay|duskcap|pawamble|canalwick|teabrim|driftlane|latchwell|moontide|nacreway|ridgepost|grovebag|tidebrim|rivetkit|leafscurry|cragroute|fieldbeat|cogwrit|miredawn|storecell|alpenguard|fishyard|quaybeat|towbank|railholt|innbet|verdelark|pasturetide|mossremedy|riftspill|crewfleet|mothsigil|glimclick|mintpool|harborfive|rootspell|charterward|grasscall|kerbline|duskflare|gearfield|glintbug|cacheglow|sunward|rushbell|pantry|frostpass|oldroad|meadowflight)/[a-z]+[.]png|(?:wayside|sunpane|goldrind|hearthpine|wavewyrm|deepbore|looprail|needleway|emberwood|tickwatch|hourspire|floeherd|tundramat|ribbonbay|brinebreak|keelpit|ribshore|cherryplate|jetmalt|vaultsilk|giltstripe|reedspire|cinnapool|ditchward|latchspan|rotturn|shareleaf|flarelock|dayvault|branchpin|thistleline|rillmark|alderchew|waxwelt|quillcap|pealcast|rainmaw|groovefold|velvetake|opalrime|emberbirch|shellfair|reednest|cutgalley|rushcabin|eaveskeep|beamcroft|puffwhirl|hushfruit|eelward|underflow|dayward|bluewing|stringbright|toybriar|highswath|cragkid|keywatch|sealbench|freshwalk|batchbay|ochrepool|sunbark|roseling|brinehollow|bellmoor|cloudmedusa|teaweald|leafstep|gemwright|verdantcourt|amberveil|siroccourt|mistfern|bladeclub|plumepaint|moontroupe|updrift|snowcarrier|heatworn|cinderthroat|canterpost|reinwright|braidvale|cloudculm|propbank|brackroot|stillpetal|violetacre|stratacamp|relicshale|wickglass|gullflare|doorbell|brickmarch|cantorwell|ogeefall|crowdfold|pulsepark|shellbarter|reefspire|bunlane|wrenbrake|embermint|mintwell|pawlkeep|rayvault|cocoonhill|paddygold|liftline|roofsprig|chainford|tidemark|sporevale|gillsong|vaultstep|gripstone|dustbloom|ochregap|hidefair|solewick|quillrun|dovespire|bastwood|flaxfen|pinlane|pressbay|prismhush|deepfare|sapstitch|boughshell|salttrace|brinefold|crownrow|tiltvale|vigilwax|marrowarch|larkden|larkflat|framegate|staraisle|charterbay|pikehall|vinecross|bromelvale|fleecebay|gritfold|voltpetal|thunderward|runstone|roadwright|nacregill|blindwater|lanehouse|splitwake|boltloft|tarhaven|ochrestep|feltstream|rushbraid|reedquay|rootwick|sporevault|skerryfolk|spindrift|solpatio|nouvelle|driftward|rimeswitch|twistfen|hartmere|scaldbeck|cloverpail|bowhollow|chordstead|warpcrest|brinecot|rosechapel|vesperbay|loanbridge|stackmere|underhaul|veinspan|bellowsrest|hopgarth|pearwain|scoredeck|railbend|leafpress|ochrecoil|petalcourt|blossomford|plumbdeep|batspire|silkfold|lockbend|kettleacre|pinehalter|snowiron|packridge|spanrock|dunepalm|knotshore|tallowquay|routebell|limebar|woadvale|flintwatch|turnwell|hyssopgate|crustwick|vespervine|briarbank|violetcut|hushvault|oatsway|rushmere|bronzechime|sleetstar|parkbend|presswalk|curbcraft|branchwake|foamline|coalrest|pomerill|giltleaf|tiderise|woolgate|oarholt|goldskein|stagfold|voltrow|winterhaul|hearthstride|ashlaunder|rushford|crusthaven|swimwick|vellumstar|cairnwatch|pipledge|mintcourt|brinepear|slatechain|tractionhill|linenwake|scoriawake|codexmere|curdwell|luxrow|chafford|kitespur|cragvow|underspill|hoofwell|sedgehide|barterhall|seedfoot|wolfbar|walnutrise|twinegate|roundsett|astralock|spoutlane|rainline|wispbank|violetwell|hearthcourt|dunford|quireford|shalewind|cragline|pipwell|hubway|mycelune|fluxhill|brasswick|kitepark|butterfold|reedmere|cragwatch|oakstain|velvetpin|irisrun|embercopse|vaultwater|alderpad|meridian|jessvale|veinfall|vitrelle|leaflight|bellreach|spokehill|rushfen|oatwatch|capcellar|flintbend|gloamleaf|spinrow|crustmere|lowstrand|combwell|brinebell|mossveil|saffronway|foamcourt|crownscar|chalkwick|pinekerf|driftice|summergold|rainford|pearlfen|fernline|maltfield|coppersnout|slatecut|peakrest|vesperhall|skyrail|fernwick|foxrelay|boughway|walnut|drownwell|lockmere|redwick|reedbend|kestrel|skerry|pennypop|greywold|fellbeck|brooklinen|rowanstep|honeystring|frosthearth|asterhall|westmere|saffron|weftwood|northline|lanecrest|hillfold|ravenfell|emberpost|brinehook|runwood|ironvein|havenflat|crustmill|solstice|eastbank|glimmerdeep|cutstone|rosebank|gilden|bookhaven|lockwater|sunvale|claywick|crosswalk|vaultdeep|millbank|greenhollow|timbercross|oakrest)/[a-z-]+[.]glb)',v['file']):
                    raise ValueError(path)
                # Partial clones lazily fetch only selected Git blobs.
                data = path.read_bytes() if path.exists() else subprocess.check_output(
                    ['git','show','HEAD:'+v['file']])
                if digest(data)!=v['sha256']:
                    raise ValueError(path)
                (a.out/path.parent).mkdir(parents=True,exist_ok=True)
                (a.out/path).write_bytes(data)
            shutil.copyfile('LICENSING.md',a.out/'LICENSING.md')
            (a.out/'manifest.json').write_text(json.dumps(selection,indent=2))
            name, version = "selection", "1.0"
            market_ids = {k for k in db if k.startswith(prefix)}
            if set(selection) == market_ids:
                name, version = "cinderfair", "0.2.0"
            write_pack(a.out, name, version, selection)
