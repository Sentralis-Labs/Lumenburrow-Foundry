"""Audit a fresh checkout before any generation. Report recorded evidence only."""
from hashlib import sha256
import json
import os
import re
from pathlib import Path
from urllib.parse import quote

from tools.rights import check_record
from tools.validate import png

MODEL_FOLDERS = frozenset("""
dunetrace
pearbell
embergrid
glazewick
prismcourt
runlet
sedgeway
moorcut
turfhold
postroom
maplesap
couriers
forgehall
parcelmill
oretram
cutbank
graftshop
fruitforms
fulling
tenter
crossrotor
burial
dropoff
recovery
lockhouse
watchroom
berth
buffetcar
skyfair
windshop
waxworks
wickhall
hazelwood
wattle
highwater
siltworks
sandcourt
courtguest
halfpark
benchline
podgrove
beanrise
runehall
keyglyph
curbloop
walklight
briarwalk
petalshop
balmward
wardlinen
skyturf
windhaul
rimehall
frostseat
pitaya
moonbrush
ironwrit
gaolpost
cogpets
springcase
pupdash
trialtent
sapgrove
boilhouse
cherryslope
beanwheel
crownstone
diescale
skyrally
windcrew
australis
pebbleice
blushrow
jamleaf
stratavault
bonemount
onair
uplinkvan
cupule
capnook
embernest
whelpwing
sunrind
coolzest
driftboom
hoopfire
waxvault
waxguard
baydeck
curbfleet
keelcove
chartberth
velvetmoon
trickbox
cluckyard
farmflock
kiwivine
fruitgrade
feasttent
feastware
slagvault
slaggolem
pandapark
pandakin
redcrown
rubypress
puttgreen
puttgate
houndyard
houndpack
cycadvale
blockdino
lagoonwalk
lagoonboat
bloomware
tapestore
fruitmarch
orbitgate
orbitfleet
glassrise
atriumdesk
botbay
portbots
foodwheels
curbcrew
xenobloom
xenobeast
lunardome
moonbuggy
deskfang
pupilpod
plumegate
plumebird
brinegrid
depthcrew
mossden
cloverkin
glowrink
glidesquad
crestguard
crestmount
fudgevault
trufflekin
grassstrip
cropwings
nightquay
wakejet
reedlodge
brookpaws
boughfort
hootwatch
sunglyph
gemcarapace
mallbay
tailorline
trenchlab
finpod
shellcove
tinyfins
fleecemead
tuftfolk
moonbrew
purrward
motorcourt
mintroom
blockfleet
pouryard
dunekin
dyecamp
frostline
puckclub
ironstep
hangarbay
thimbleton
crumbfolk
runekeep
coreguard
streetcare
bayworks
courtband
songaisle
plainstride
grasshunt
saltwing
tidecourt
mistfluke
cloudstead
brackenfold
heatherlea
nightsplice
dashcrew
windvow
mossward
sirenline
scanbay
highstoop
mewsward
oregate
rockhaul
flaretail
loopcloud
crumbkin
hearthloaf
vinekin
perchpost
powdertread
poleslope
fieldgear
grainrise
budhome
seedwing
skyseat
orbitshow
finmate
bootybay
quillhall
vellumkin
tickspire
brassbeak
forkhaul
crateyard
gourdglow
sheetfolk
frillpark
rangerbug
prismyard
tagteam
windquay
cloudsail
swanstage
swanstep
reefhall
finpool
lilygig
croakcrew
sunstation
voltcrew
sunconvoy
vaultarch
vesperwing
windmesa
sandbloom
postpin
giftwrap
ramworks
junkbin
steamrim
heatfin
thorncourt
moonpetal
vaultsleep
nightwatch
spicegate
dunekit
waxcote
honeynook
foliofront
quillcase
railshift
tramway
basaltbay
aeriecliff
redstilt
drycod
vitriol
alembics
bridlearch
saddletree
moonfen
reedcall
nightspire
glassmoth
crocusrow
stigmatray
goosegreen
downflock
bluefloe
sealbank
petalwalk
pinkbough
tidevault
brineseal
skycarve
chordkite
starparking
tailchrome
nutbridge
tufttail
vinebend
raisinrack
masquehall
velvetstep
spiraltide
pinchwalk
sodaparlor
scooptop
gumtree
gumjoey
goldbay
goldledger
galegrid
galefleet
sunperch
sunbird
quillhouse
quillchart
blacksmoke
silkbell
pinkwater
sievebill
floatport
winglake
quiltden
pincurl
duskcourt
nightvelvet
orangebath
capycove
arrowgreen
yewbow
cedarmat
blackbelt
froststage
spiralpair
plantbay
keephex
liftjaw
yardlift
eyeclinic
dental
vetward
physiogym
hearinglab
limbworks
dispensary
mobility
apronfleet
fieldlights
soundhall
flowhall
mechhall
colorhall
rollpath
rollgate
rollstand
rollscore
plasterbay
vaultbay
oakattic
gutterstone
stairbay
hatchbay
alebooth
fluebay
vanillabay
pepperhill
quillyard
rootcrop
cardamom
clovefield
nutmeghull
sesameyard
forebay
bypassbay
refugewall
trashrake
chainwater
leverwell
pressurehall
bellquay
shaftwalk
skipdrive
orestop
brattice
minebench
rockbolt
sumptrain
corevault
wavecut
blowarch
brineshelf
cavejetty
grottohome
tidewinch
seaecho
wrackline
chainfolio
vaultstacks
pagehoist
inklock
mirrorverse
codexwheel
oathpress
echoindex
wardpass
wardhush
hilllitter
wardheat
linenboil
balmworks
herbmill
wardsupper
quaystore
hoistbay
slingshed
riverpress
tallydesk
tollproof
loadtwine
dockscale
snowshed
rimevault
cliffstep
hightread
talusworks
driftguard
meltarch
ridgecache
courtstep
courtwalk
porchfold
glassporch
entrybench
yardcoop
potledge
shadecloth
drycrown
dryroots
sunthicket
dryvine
ochregrass
thornpad
wingseed
dryfruit
poolmoss
fenraft
moorplug
sodbank
carrwood
rushpatch
reedhook
rushbale
sandface
duneslack
boardrise
dunecrib
saltleaf
dunerush
wadernest
tidetrack
nursetrunk
rootplate
hollowden
rotwood
barkfall
shelfcap
woodholes
windthrow
orchdrip
rootbasin
graftyard
stockrow
frostwrap
fruitcloak
scioncase
treebrace
grainpatch
oatfield
hayrack
hayloft
grainclean
feedfloor
foddercut
grainbin
oxhouse
mulebay
stocklane
restpen
tackwash
fieldyoke
drinkpad
grazepond
curdcellar
coolpass
rindcare
wheelturn
wraproom
cheesemart
canroute
chillcart
railpit
railshop
railcrew
ballastcar
signalcabin
switchframe
railgauge
wheelbench
slipbase
launchpad
tugquay
portskiff
floatshop
hullpatch
dockpower
quayboom
trapdeck
flyloft
scenewagon
flatshop
promptdesk
cuebox
roadcase
dropcloth
curbisle
farebay
coachramp
busboard
tickethelp
fareline
routeaudio
transitbag
vaulttrack
stackbay
maptube
chartrest
filmreader
filmstore
mendpaper
packetline
framejig
hingevice
partswall
boltgrade
solelast
zipmend
motorcare
shaftline
steamline
roastline
trayrinse
dishbelt
cookchill
prepbank
cratepass
hotroute
mainjoint
pipedrop
districtheat
heatswap
ductwalk
ductbend
mainwatch
draincrew
rootflask
dewcoil
growthbay
lampseed
seedvault
sproutdesk
sporeglass
herbchart
civicrib
hallporch
judgebench
oathseat
heraldloft
tollroom
townseal
ritualrail
cliffhex
stairhex
sailhex
cranehex
nethex
lamphex
cliffmill
hexboatyard
canalroom
gablelock
sillseat
housebarge
teacockle
nooklamp
reedbed
linenlock
surveyhut
gridcamp
cellcache
ropegrid
trailtech
tentpack
postridge
boxridge
steppehall
sunroof
feltroom
windtent
inncloth
saddlerest
bluecaravan
wheatinn
orbitalbay
cargospur
moontruck
roverlift
moonport
capsulecar
probetug
relaycrane
meadowfox
burrowfox
pondheron
reedheron
pinehare
hareholt
tapirpool
tapirbank
gearmount
hangerbay
packforms
harnessrail
kitlocker
helmrack
bootstand
loadwall
snowlab
galeprobe
grainhex
guildhex
riverhex
ridgehex
fanbank
shellfin
pearldome
wreckchoir
dunemouth
coalcoil
resinrow
galeperch
crownclaw
loopliner
skygirder
briarjaw
dewsnare
dillhouse
tendrilrow
velvetkey
fancrest
hazelbend
bowhall
sapburrow
leafraid
barkmill
emberseed
pawstation
froststride
finwax
tidestrip
ringrill
dateloom
crookguest
bitewood
knotcourt
chipglaze
glimmerfen
kneewater
racketrow
squashway
bankroot
ridgecrop
mossrein
trailhorn
dutywick
tollstone
snareway
orbsilk
vacrow
jetlane
arborbend
vinebell
maskfire
finwake
nuthearth
burrvale
castwheel
hammerdeep
deckfix
skatebolt
garbrow
hemshop
tideclaw
mooncreel
nectarglen
flutterrest
eaveroom
beambay
rainsill
ginkgowalk
sunvane
haliteway
surveyorn
gypslight
matyard
vaultline
nutletter
catkinrail
crownwhirl
giltstride
crimsoncrate
rubyfen
vesperkey
lumeniris
softreel
berryspindle
burloak
mottlecap
sunpalm
ochrewell
mintlock
mintway
bellheath
heatherhaul
cueclub
strikebay
rosehall
rosethread
riftmouth
nightspan
campquill
rookfield
brassdeep
goldcurrent
peepbank
oxbend
dillcroft
coldrow
docketrow
oakcircuit
zipwake
pinecourse
ashvault
claykin
loamrest
mosscradle
pivotreed
tickmantel
madderweft
fringegate
redladle
stockrail
oysterline
ebbcut
shellgold
dawnclose
cutglow
violetfault
limecourt
bluebreak
mortarcamp
ashmend
matstone
olivefold
boghitch
logspan
mistlinen
miststep
loopport
apronlight
griffstone
veinrise
nookettle
rootbank
nutglean
burrwood
hearthstrap
shellstead
sproutmalt
binehill
tokenloop
pulsehall
latchtail
siltvault
nileplume
rushwing
loafkeep
rimewatch
postloft
sealwind
leafcourt
larkmaze
cragbleat
droverbell
airfold
ironzig
pingkin
chordsink
honeyturn
caneshade
rainfold
vinespan
delfbloom
hearthblue
reinwake
sunbull
eavesfolk
zincroft
waxmark
chimehall
wellveil
mistpipe
bellrun
turncall
reedholm
stepwater
brothbarrel
mossheel
ivorycamp
russetwall
wayside sunpane goldrind hearthpine wavewyrm deepbore looprail needleway emberwood
tickwatch hourspire floeherd tundramat ribbonbay brinebreak keelpit ribshore
cherryplate jetmalt vaultsilk giltstripe reedspire cinnapool ditchward latchspan
rotturn shareleaf flarelock dayvault branchpin thistleline rillmark alderchew
waxwelt quillcap pealcast rainmaw groovefold velvetake opalrime emberbirch
shellfair reednest cutgalley rushcabin eaveskeep beamcroft puffwhirl hushfruit
eelward underflow dayward bluewing stringbright toybriar highswath cragkid keywatch
sealbench freshwalk batchbay ochrepool sunbark roseling brinehollow bellmoor
cloudmedusa teaweald leafstep gemwright verdantcourt amberveil siroccourt mistfern
bladeclub plumepaint moontroupe updrift snowcarrier heatworn cinderthroat
canterpost reinwright braidvale cloudculm propbank brackroot stillpetal violetacre
stratacamp relicshale wickglass gullflare doorbell brickmarch cantorwell ogeefall
crowdfold pulsepark shellbarter reefspire bunlane wrenbrake embermint mintwell
pawlkeep rayvault cocoonhill paddygold liftline roofsprig chainford tidemark
sporevale gillsong vaultstep gripstone dustbloom ochregap hidefair solewick
quillrun dovespire bastwood flaxfen pinlane pressbay prismhush deepfare sapstitch
boughshell salttrace brinefold crownrow tiltvale vigilwax marrowarch larkden
larkflat framegate staraisle charterbay pikehall vinecross bromelvale fleecebay
gritfold voltpetal thunderward runstone roadwright nacregill blindwater lanehouse
splitwake boltloft tarhaven ochrestep feltstream rushbraid reedquay rootwick
sporevault skerryfolk spindrift solpatio nouvelle driftward rimeswitch twistfen
hartmere scaldbeck cloverpail bowhollow chordstead warpcrest brinecot rosechapel
vesperbay loanbridge stackmere underhaul veinspan bellowsrest hopgarth pearwain
scoredeck railbend leafpress ochrecoil petalcourt blossomford plumbdeep batspire
silkfold lockbend kettleacre pinehalter snowiron packridge spanrock dunepalm
knotshore tallowquay routebell limebar woadvale flintwatch turnwell hyssopgate
crustwick vespervine briarbank violetcut hushvault oatsway rushmere bronzechime
sleetstar parkbend presswalk curbcraft branchwake foamline coalrest pomerill
giltleaf tiderise woolgate oarholt goldskein stagfold voltrow winterhaul
hearthstride ashlaunder rushford crusthaven swimwick vellumstar cairnwatch pipledge
mintcourt brinepear slatechain tractionhill linenwake scoriawake codexmere curdwell
luxrow chafford kitespur cragvow underspill hoofwell sedgehide barterhall seedfoot
wolfbar walnutrise twinegate roundsett astralock spoutlane rainline wispbank
violetwell hearthcourt dunford quireford shalewind cragline pipwell hubway mycelune
fluxhill brasswick kitepark butterfold reedmere cragwatch oakstain velvetpin
irisrun embercopse vaultwater alderpad meridian jessvale veinfall vitrelle
leaflight bellreach spokehill rushfen oatwatch capcellar flintbend gloamleaf
spinrow crustmere lowstrand combwell brinebell mossveil saffronway foamcourt
crownscar chalkwick pinekerf driftice summergold rainford pearlfen fernline
maltfield coppersnout slatecut peakrest vesperhall skyrail fernwick foxrelay
boughway walnut drownwell lockmere redwick reedbend kestrel skerry pennypop
greywold fellbeck brooklinen rowanstep honeystring frosthearth asterhall westmere
saffron weftwood northline lanecrest hillfold ravenfell emberpost brinehook runwood
ironvein havenflat crustmill solstice eastbank glimmerdeep cutstone rosebank gilden
bookhaven lockwater sunvale claywick crosswalk vaultdeep millbank greenhollow
timbercross
oakrest
""".split())


def model_path(path):
    match = re.fullmatch(r'portable/([a-z]+)/[a-z-]+[.]glb', path)
    return bool(match and match[1] in MODEL_FOLDERS)


PIXEL_FOLDERS = frozenset("""
leadvine
rainpocket
moorwick
maplesyrup
forgeshift
pitshift
budcare
clothyard
cryptsigns
sortables
canalwatch
nightporter
hillwind
waxlight
hurdles
sunspill
courtflow
streetshot
podrake
runespark
cityjoin
roseloop
wardglow
liftflag
icespell
pitayapick
wardkey
tickshop
wagloop
sapsong
roastday
mintmark
flarerise
snowmarch
jamdrop
fossilview
newsline
nutwhirl
shellrock
summerpour
hooptap
dripwax
liftarm
redpennant
hatpop
peckyard
kiwirun
cupcheer
ventpulse
pandachew
rubyjuice
puttshot
houndwag
cycadhatch
lagoontide
orbitblink
liftlight
botcharge
curbflip
sporepop
lunascan
blinkbook
plumefan
sonarring
burrowwink
glintspin
listflag
meltpot
fieldwind
voltrail
berrylane
snowcut
deepweir
skychain
taxiglow
otterloot
featherpost
lumencut
otterbend
leafhold
duskseal
mallcard
divepanel
saltstar
softskein
broomjar
moonwork
finflow
skyhaunt
nightkey
pourcrew
tasselrun
rinkrush
coldrift
bogplank
sunkenroad
rootrail
servodash
nibblenook
runefall
worklight
harpbeat
thorncamp
runeveil
foamfall
signalbox
tradegust
breezepod
moorbell
ropewalk
lambent
drystack
pawprint
slurpstrip
prayerchime
pulsegrid
lureflight
shiftstep
forgebeat
dockdance
stardross
racedash
bunbeat
leaflens
pistesign
canopycord
pisteturn
spacebelt
skycourse
reelcrop
boughbeat
pitpulse
orbitfix
budmail
starpass
finflag
stubblelane
mossletter
orbitchart
reefrun
inkfolio
chimeday
forkbeat
seahex
springtask
leafloop
quillpath
brassmesh
stockpath
spookfair
frillfind
powerhit
patchrail
dinospoor
beamgrid
quayspin
swanbow
tankview
reedjam
sunpulse
skyplank
reefwall
lotuswalk
sunbus
roseglass
mesasun
postrobe
ramcycle
hisspool
thornbud
steamveil
wildcurse
menufocus
abbeyclay
loomtrim
decksteel
calcirock
mourning
saffronpot
waxlace
vellumshop
farecard
puffinpin
fjordflag
wakefoam
trackpulse
inkspell
apiarydance
lanternpier
bookmaze
pollenbend
coppertram
copperwort
shoesign
pondsong
wingglass
goldpollen
flockfeed
retortfire
stablebell
fenlight
silkhalo
copperflow
coachyard
rushway
wingpath
sealwake
pinkwind
saffronwind
meadowmarch
frostsurf
petalrain
crocusspring
grassrun
icefault
cherrystone
lostpage
airchord
lotlight
nutcrack
tidegate
skyspan
neonlane
oaklink
tidecipher
windchord
reelpad
acornhop
sungrape
ribbonvalse
shellsprint
chillcone
vineline
rubyrunner
tidefoam
mintaisle
winerywind
waltzlight
tidalstep
sodafizz
bushtrail
tallycoin
seavolt
hearthwing
mapquay
gumtrail
vaultband
seaexport
coalflight
inking
bushdance
tallies
windwatch
fireplume
mapmarks
riftlife
pinknest
airsign
hotrift
bellreef
mudflat
piersign
heatwave
driftbell
flockstep
skytaxi
pinwheel
fangcrest
soakfruit
threadway
garnetrun
wingpipe
bathrun
quiltplay
veillight
batroost
spafoam
bullseye
dojostar
skaterink
targetlane
matseam
iceribbon
crowdpath
arrowmark
formstep
bladeglint
crowdcheer
crowpen
liftpanel
saltspur
scentstall
skyplume
metrojet
mawfen
jarvine
brassguest
reedgable
clayhive
cloverow
pawpost
surfwalk
datewell
fangroom
tessera
fenlit
squashbell
croproot
shellstride
tariffway
webglen
washwheel
violetbay
foxwake
burrgold
slagrow
kickline
thimbleway
shoretin
petalflight
garretglow
autumngate
brinetrace
sparglow
twistfloor
nutpost
coronetfair
blushbog
prismveil
loomvale
hearthcap
clayvista
ridespur
briarbell
pocketlane
silkstitch
duskvein
marchtent
driftbit
willripple
frostjar
writdesk
cordpine
emberling
pinetray
tickspin
knotmart
slurprow
mudrun
goldleaf
dopgem
setclub
ashhoist
oilmark
peatwalk
poolhiss
gatecrowd
chiselcut
hearthvale
leafroad
towild
hoprise
prizepin
sluicedrop
weircatch
rimepuff
skymark
mazeglen
trekcrest
potglen
humkey
syruprow
limbcrest
woodmark
friezegold
rowrise
wayfinding hearthmarks guild starvault burrowfolk saltmarsh deepvault
castleward bitgarden runeplate nightbloom ironworks stonecourt tideglass
winterkeep glasshouse ridgefold posthorn orbitglass cairnview shellbay
seedplot craftfolk boughbell brookcast russetrow loomfloor orehaul darkchain
hedgefield cityway grottofen civicdesk taluspass atollight dunewick
hourspring rimeveil finknot pennquay duskcap pawamble canalwick teabrim
driftlane latchwell moontide nacreway ridgepost grovebag tidebrim rivetkit
leafscurry cragroute fieldbeat cogwrit miredawn storecell alpenguard
fishyard quaybeat towbank railholt innbet verdelark pasturetide mossremedy
riftspill crewfleet mothsigil glimclick mintpool harborfive rootspell
charterward grasscall kerbline duskflare gearfield glintbug cacheglow
sunward rushbell feastboard cloudbean floodstep bellgear rillkin chimecrew
pantry frostpass oldroad meadowflight
""".split())


def pixel_path(path):
    match = re.fullmatch(r'portable/([a-z]+)/[a-z]+[.]png', path)
    return bool(match and match[1] in PIXEL_FOLDERS)


COLLECTIONS = {
    "loadwall": ("loadwall.json", "0.1.0"),
    "bootstand": ("bootstand.json", "0.1.0"),
    "helmrack": ("helmrack.json", "0.1.0"),
    "kitlocker": ("kitlocker.json", "0.1.0"),
    "harnessrail": ("harnessrail.json", "0.1.0"),
    "packforms": ("packforms.json", "0.1.0"),
    "hangerbay": ("hangerbay.json", "0.1.0"),
    "gearmount": ("gearmount.json", "0.1.0"),
    "tapirbank": ("tapirbank.json", "0.1.0"),
    "tapirpool": ("tapirpool.json", "0.1.0"),
    "hareholt": ("hareholt.json", "0.1.0"),
    "pinehare": ("pinehare.json", "0.1.0"),
    "reedheron": ("reedheron.json", "0.1.0"),
    "pondheron": ("pondheron.json", "0.1.0"),
    "burrowfox": ("burrowfox.json", "0.1.0"),
    "meadowfox": ("meadowfox.json", "0.1.0"),
    "relaycrane": ("relaycrane.json", "0.1.0"),
    "probetug": ("probetug.json", "0.1.0"),
    "capsulecar": ("capsulecar.json", "0.1.0"),
    "moonport": ("moonport.json", "0.1.0"),
    "roverlift": ("roverlift.json", "0.1.0"),
    "moontruck": ("moontruck.json", "0.1.0"),
    "cargospur": ("cargospur.json", "0.1.0"),
    "orbitalbay": ("orbitalbay.json", "0.1.0"),
    "wheatinn": ("wheatinn.json", "0.1.0"),
    "bluecaravan": ("bluecaravan.json", "0.1.0"),
    "saddlerest": ("saddlerest.json", "0.1.0"),
    "inncloth": ("inncloth.json", "0.1.0"),
    "windtent": ("windtent.json", "0.1.0"),
    "feltroom": ("feltroom.json", "0.1.0"),
    "sunroof": ("sunroof.json", "0.1.0"),
    "steppehall": ("steppehall.json", "0.1.0"),
    "boxridge": ("boxridge.json", "0.1.0"),
    "postridge": ("postridge.json", "0.1.0"),
    "tentpack": ("tentpack.json", "0.1.0"),
    "trailtech": ("trailtech.json", "0.1.0"),
    "ropegrid": ("ropegrid.json", "0.1.0"),
    "cellcache": ("cellcache.json", "0.1.0"),
    "gridcamp": ("gridcamp.json", "0.1.0"),
    "surveyhut": ("surveyhut.json", "0.1.0"),
    "linenlock": ("linenlock.json", "0.1.0"),
    "reedbed": ("reedbed.json", "0.1.0"),
    "nooklamp": ("nooklamp.json", "0.1.0"),
    "teacockle": ("teacockle.json", "0.1.0"),
    "housebarge": ("housebarge.json", "0.1.0"),
    "sillseat": ("sillseat.json", "0.1.0"),
    "gablelock": ("gablelock.json", "0.1.0"),
    "canalroom": ("canalroom.json", "0.1.0"),
    "hexboatyard": ("hexboatyard.json", "0.1.0"),
    "cliffmill": ("cliffmill.json", "0.1.0"),
    "lamphex": ("lamphex.json", "0.1.0"),
    "nethex": ("nethex.json", "0.1.0"),
    "cranehex": ("cranehex.json", "0.1.0"),
    "sailhex": ("sailhex.json", "0.1.0"),
    "stairhex": ("stairhex.json", "0.1.0"),
    "cliffhex": ("cliffhex.json", "0.1.0"),
    "ritualrail": ("ritualrail.json", "0.1.0"),
    "townseal": ("townseal.json", "0.1.0"),
    "tollroom": ("tollroom.json", "0.1.0"),
    "heraldloft": ("heraldloft.json", "0.1.0"),
    "oathseat": ("oathseat.json", "0.1.0"),
    "judgebench": ("judgebench.json", "0.1.0"),
    "hallporch": ("hallporch.json", "0.1.0"),
    "civicrib": ("civicrib.json", "0.1.0"),
    "herbchart": ("herbchart.json", "0.1.0"),
    "sporeglass": ("sporeglass.json", "0.1.0"),
    "sproutdesk": ("sproutdesk.json", "0.1.0"),
    "seedvault": ("seedvault.json", "0.1.0"),
    "lampseed": ("lampseed.json", "0.1.0"),
    "growthbay": ("growthbay.json", "0.1.0"),
    "dewcoil": ("dewcoil.json", "0.1.0"),
    "rootflask": ("rootflask.json", "0.1.0"),
    "draincrew": ("draincrew.json", "0.1.0"),
    "mainwatch": ("mainwatch.json", "0.1.0"),
    "ductbend": ("ductbend.json", "0.1.0"),
    "ductwalk": ("ductwalk.json", "0.1.0"),
    "heatswap": ("heatswap.json", "0.1.0"),
    "districtheat": ("districtheat.json", "0.1.0"),
    "pipedrop": ("pipedrop.json", "0.1.0"),
    "mainjoint": ("mainjoint.json", "0.1.0"),
    "hotroute": ("hotroute.json", "0.1.0"),
    "cratepass": ("cratepass.json", "0.1.0"),
    "prepbank": ("prepbank.json", "0.1.0"),
    "cookchill": ("cookchill.json", "0.1.0"),
    "dishbelt": ("dishbelt.json", "0.1.0"),
    "trayrinse": ("trayrinse.json", "0.1.0"),
    "roastline": ("roastline.json", "0.1.0"),
    "steamline": ("steamline.json", "0.1.0"),
    "shaftline": ("shaftline.json", "0.1.0"),
    "motorcare": ("motorcare.json", "0.1.0"),
    "zipmend": ("zipmend.json", "0.1.0"),
    "solelast": ("solelast.json", "0.1.0"),
    "boltgrade": ("boltgrade.json", "0.1.0"),
    "partswall": ("partswall.json", "0.1.0"),
    "hingevice": ("hingevice.json", "0.1.0"),
    "framejig": ("framejig.json", "0.1.0"),
    "packetline": ("packetline.json", "0.1.0"),
    "mendpaper": ("mendpaper.json", "0.1.0"),
    "filmstore": ("filmstore.json", "0.1.0"),
    "filmreader": ("filmreader.json", "0.1.0"),
    "chartrest": ("chartrest.json", "0.1.0"),
    "maptube": ("maptube.json", "0.1.0"),
    "stackbay": ("stackbay.json", "0.1.0"),
    "vaulttrack": ("vaulttrack.json", "0.1.0"),
    "transitbag": ("transitbag.json", "0.1.0"),
    "routeaudio": ("routeaudio.json", "0.1.0"),
    "fareline": ("fareline.json", "0.1.0"),
    "tickethelp": ("tickethelp.json", "0.1.0"),
    "busboard": ("busboard.json", "0.1.0"),
    "coachramp": ("coachramp.json", "0.1.0"),
    "farebay": ("farebay.json", "0.1.0"),
    "curbisle": ("curbisle.json", "0.1.0"),
    "dropcloth": ("dropcloth.json", "0.1.0"),
    "roadcase": ("roadcase.json", "0.1.0"),
    "cuebox": ("cuebox.json", "0.1.0"),
    "promptdesk": ("promptdesk.json", "0.1.0"),
    "flatshop": ("flatshop.json", "0.1.0"),
    "scenewagon": ("scenewagon.json", "0.1.0"),
    "flyloft": ("flyloft.json", "0.1.0"),
    "trapdeck": ("trapdeck.json", "0.1.0"),
    "quayboom": ("quayboom.json", "0.1.0"),
    "dockpower": ("dockpower.json", "0.1.0"),
    "hullpatch": ("hullpatch.json", "0.1.0"),
    "floatshop": ("floatshop.json", "0.1.0"),
    "portskiff": ("portskiff.json", "0.1.0"),
    "tugquay": ("tugquay.json", "0.1.0"),
    "launchpad": ("launchpad.json", "0.1.0"),
    "slipbase": ("slipbase.json", "0.1.0"),
    "wheelbench": ("wheelbench.json", "0.1.0"),
    "railgauge": ("railgauge.json", "0.1.0"),
    "switchframe": ("switchframe.json", "0.1.0"),
    "signalcabin": ("signalcabin.json", "0.1.0"),
    "ballastcar": ("ballastcar.json", "0.1.0"),
    "railcrew": ("railcrew.json", "0.1.0"),
    "railshop": ("railshop.json", "0.1.0"),
    "railpit": ("railpit.json", "0.1.0"),
    "chillcart": ("chillcart.json", "0.1.0"),
    "canroute": ("canroute.json", "0.1.0"),
    "cheesemart": ("cheesemart.json", "0.1.0"),
    "wraproom": ("wraproom.json", "0.1.0"),
    "wheelturn": ("wheelturn.json", "0.1.0"),
    "rindcare": ("rindcare.json", "0.1.0"),
    "coolpass": ("coolpass.json", "0.1.0"),
    "curdcellar": ("curdcellar.json", "0.1.0"),
    "grazepond": ("grazepond.json", "0.1.0"),
    "drinkpad": ("drinkpad.json", "0.1.0"),
    "fieldyoke": ("fieldyoke.json", "0.1.0"),
    "tackwash": ("tackwash.json", "0.1.0"),
    "restpen": ("restpen.json", "0.1.0"),
    "stocklane": ("stocklane.json", "0.1.0"),
    "mulebay": ("mulebay.json", "0.1.0"),
    "oxhouse": ("oxhouse.json", "0.1.0"),
    "grainbin": ("grainbin.json", "0.1.0"),
    "foddercut": ("foddercut.json", "0.1.0"),
    "feedfloor": ("feedfloor.json", "0.1.0"),
    "grainclean": ("grainclean.json", "0.1.0"),
    "hayloft": ("hayloft.json", "0.1.0"),
    "hayrack": ("hayrack.json", "0.1.0"),
    "oatfield": ("oatfield.json", "0.1.0"),
    "grainpatch": ("grainpatch.json", "0.1.0"),
    "treebrace": ("treebrace.json", "0.1.0"),
    "scioncase": ("scioncase.json", "0.1.0"),
    "fruitcloak": ("fruitcloak.json", "0.1.0"),
    "frostwrap": ("frostwrap.json", "0.1.0"),
    "stockrow": ("stockrow.json", "0.1.0"),
    "graftyard": ("graftyard.json", "0.1.0"),
    "rootbasin": ("rootbasin.json", "0.1.0"),
    "orchdrip": ("orchdrip.json", "0.1.0"),
    "windthrow": ("windthrow.json", "0.1.0"),
    "woodholes": ("woodholes.json", "0.1.0"),
    "shelfcap": ("shelfcap.json", "0.1.0"),
    "barkfall": ("barkfall.json", "0.1.0"),
    "rotwood": ("rotwood.json", "0.1.0"),
    "hollowden": ("hollowden.json", "0.1.0"),
    "rootplate": ("rootplate.json", "0.1.0"),
    "nursetrunk": ("nursetrunk.json", "0.1.0"),
    "tidetrack": ("tidetrack.json", "0.1.0"),
    "wadernest": ("wadernest.json", "0.1.0"),
    "dunerush": ("dunerush.json", "0.1.0"),
    "saltleaf": ("saltleaf.json", "0.1.0"),
    "dunecrib": ("dunecrib.json", "0.1.0"),
    "boardrise": ("boardrise.json", "0.1.0"),
    "duneslack": ("duneslack.json", "0.1.0"),
    "sandface": ("sandface.json", "0.1.0"),
    "rushbale": ("rushbale.json", "0.1.0"),
    "reedhook": ("reedhook.json", "0.1.0"),
    "rushpatch": ("rushpatch.json", "0.1.0"),
    "carrwood": ("carrwood.json", "0.1.0"),
    "sodbank": ("sodbank.json", "0.1.0"),
    "moorplug": ("moorplug.json", "0.1.0"),
    "fenraft": ("fenraft.json", "0.1.0"),
    "poolmoss": ("poolmoss.json", "0.1.0"),
    "dryfruit": ("dryfruit.json", "0.1.0"),
    "wingseed": ("wingseed.json", "0.1.0"),
    "thornpad": ("thornpad.json", "0.1.0"),
    "ochregrass": ("ochregrass.json", "0.1.0"),
    "dryvine": ("dryvine.json", "0.1.0"),
    "sunthicket": ("sunthicket.json", "0.1.0"),
    "dryroots": ("dryroots.json", "0.1.0"),
    "drycrown": ("drycrown.json", "0.1.0"),
    "shadecloth": ("shadecloth.json", "0.1.0"),
    "potledge": ("potledge.json", "0.1.0"),
    "yardcoop": ("yardcoop.json", "0.1.0"),
    "entrybench": ("entrybench.json", "0.1.0"),
    "glassporch": ("glassporch.json", "0.1.0"),
    "porchfold": ("porchfold.json", "0.1.0"),
    "courtwalk": ("courtwalk.json", "0.1.0"),
    "courtstep": ("courtstep.json", "0.1.0"),
    "ridgecache": ("ridgecache.json", "0.1.0"),
    "meltarch": ("meltarch.json", "0.1.0"),
    "driftguard": ("driftguard.json", "0.1.0"),
    "talusworks": ("talusworks.json", "0.1.0"),
    "hightread": ("hightread.json", "0.1.0"),
    "cliffstep": ("cliffstep.json", "0.1.0"),
    "rimevault": ("rimevault.json", "0.1.0"),
    "snowshed": ("snowshed.json", "0.1.0"),
    "dockscale": ("dockscale.json", "0.1.0"),
    "loadtwine": ("loadtwine.json", "0.1.0"),
    "tollproof": ("tollproof.json", "0.1.0"),
    "tallydesk": ("tallydesk.json", "0.1.0"),
    "riverpress": ("riverpress.json", "0.1.0"),
    "slingshed": ("slingshed.json", "0.1.0"),
    "hoistbay": ("hoistbay.json", "0.1.0"),
    "quaystore": ("quaystore.json", "0.1.0"),
    "wardsupper": ("wardsupper.json", "0.1.0"),
    "herbmill": ("herbmill.json", "0.1.0"),
    "balmworks": ("balmworks.json", "0.1.0"),
    "linenboil": ("linenboil.json", "0.1.0"),
    "wardheat": ("wardheat.json", "0.1.0"),
    "hilllitter": ("hilllitter.json", "0.1.0"),
    "wardhush": ("wardhush.json", "0.1.0"),
    "wardpass": ("wardpass.json", "0.1.0"),
    "echoindex": ("echoindex.json", "0.1.0"),
    "oathpress": ("oathpress.json", "0.1.0"),
    "codexwheel": ("codexwheel.json", "0.1.0"),
    "mirrorverse": ("mirrorverse.json", "0.1.0"),
    "inklock": ("inklock.json", "0.1.0"),
    "pagehoist": ("pagehoist.json", "0.1.0"),
    "vaultstacks": ("vaultstacks.json", "0.1.0"),
    "chainfolio": ("chainfolio.json", "0.1.0"),
    "wrackline": ("wrackline.json", "0.1.0"),
    "seaecho": ("seaecho.json", "0.1.0"),
    "tidewinch": ("tidewinch.json", "0.1.0"),
    "grottohome": ("grottohome.json", "0.1.0"),
    "cavejetty": ("cavejetty.json", "0.1.0"),
    "brineshelf": ("brineshelf.json", "0.1.0"),
    "blowarch": ("blowarch.json", "0.1.0"),
    "wavecut": ("wavecut.json", "0.1.0"),
    "corevault": ("corevault.json", "0.1.0"),
    "sumptrain": ("sumptrain.json", "0.1.0"),
    "rockbolt": ("rockbolt.json", "0.1.0"),
    "minebench": ("minebench.json", "0.1.0"),
    "brattice": ("brattice.json", "0.1.0"),
    "orestop": ("orestop.json", "0.1.0"),
    "skipdrive": ("skipdrive.json", "0.1.0"),
    "shaftwalk": ("shaftwalk.json", "0.1.0"),
    "bellquay": ("bellquay.json", "0.1.0"),
    "pressurehall": ("pressurehall.json", "0.1.0"),
    "leverwell": ("leverwell.json", "0.1.0"),
    "chainwater": ("chainwater.json", "0.1.0"),
    "trashrake": ("trashrake.json", "0.1.0"),
    "refugewall": ("refugewall.json", "0.1.0"),
    "bypassbay": ("bypassbay.json", "0.1.0"),
    "forebay": ("forebay.json", "0.1.0"),
    "sesameyard": ("sesameyard.json", "0.1.0"),
    "nutmeghull": ("nutmeghull.json", "0.1.0"),
    "clovefield": ("clovefield.json", "0.1.0"),
    "cardamom": ("cardamom.json", "0.1.0"),
    "rootcrop": ("rootcrop.json", "0.1.0"),
    "quillyard": ("quillyard.json", "0.1.0"),
    "pepperhill": ("pepperhill.json", "0.1.0"),
    "vanillabay": ("vanillabay.json", "0.1.0"),
    "fluebay": ("fluebay.json", "0.1.0"),
    "alebooth": ("alebooth.json", "0.1.0"),
    "hatchbay": ("hatchbay.json", "0.1.0"),
    "stairbay": ("stairbay.json", "0.1.0"),
    "gutterstone": ("gutterstone.json", "0.1.0"),
    "oakattic": ("oakattic.json", "0.1.0"),
    "vaultbay": ("vaultbay.json", "0.1.0"),
    "plasterbay": ("plasterbay.json", "0.1.0"),
    "rollscore": ("rollscore.json", "0.1.0"),
    "rollstand": ("rollstand.json", "0.1.0"),
    "rollgate": ("rollgate.json", "0.1.0"),
    "rollpath": ("rollpath.json", "0.1.0"),
    "colorhall": ("colorhall.json", "0.1.0"),
    "mechhall": ("mechhall.json", "0.1.0"),
    "flowhall": ("flowhall.json", "0.1.0"),
    "soundhall": ("soundhall.json", "0.1.0"),
    "fieldlights": ("fieldlights.json", "0.1.0"),
    "apronfleet": ("apronfleet.json", "0.1.0"),
    "mobility": ("mobility.json", "0.1.0"),
    "dispensary": ("dispensary.json", "0.1.0"),
    "limbworks": ("limbworks.json", "0.1.0"),
    "hearinglab": ("hearinglab.json", "0.1.0"),
    "physiogym": ("physiogym.json", "0.1.0"),
    "vetward": ("vetward.json", "0.1.0"),
    "dental": ("dental.json", "0.1.0"),
    "eyeclinic": ("eyeclinic.json", "0.1.0"),
    "leadvine": ("leadvine.json", "0.1.0"),
    "rainpocket": ("rainpocket.json", "0.1.0"),
    "moorwick": ("moorwick.json", "0.1.0"),
    "maplesyrup": ("maplesyrup.json", "0.1.0"),
    "forgeshift": ("forgeshift.json", "0.1.0"),
    "pitshift": ("pitshift.json", "0.1.0"),
    "budcare": ("budcare.json", "0.1.0"),
    "clothyard": ("clothyard.json", "0.1.0"),
    "cryptsigns": ("cryptsigns.json", "0.1.0"),
    "sortables": ("sortables.json", "0.1.0"),
    "canalwatch": ("canalwatch.json", "0.1.0"),
    "nightporter": ("nightporter.json", "0.1.0"),
    "hillwind": ("hillwind.json", "0.1.0"),
    "waxlight": ("waxlight.json", "0.1.0"),
    "hurdles": ("hurdles.json", "0.1.0"),
    "sunspill": ("sunspill.json", "0.1.0"),
    "courtflow": ("courtflow.json", "0.1.0"),
    "streetshot": ("streetshot.json", "0.1.0"),
    "podrake": ("podrake.json", "0.1.0"),
    "runespark": ("runespark.json", "0.1.0"),
    "cityjoin": ("cityjoin.json", "0.1.0"),
    "roseloop": ("roseloop.json", "0.1.0"),
    "wardglow": ("wardglow.json", "0.1.0"),
    "liftflag": ("liftflag.json", "0.1.0"),
    "icespell": ("icespell.json", "0.1.0"),
    "pitayapick": ("pitayapick.json", "0.1.0"),
    "wardkey": ("wardkey.json", "0.1.0"),
    "tickshop": ("tickshop.json", "0.1.0"),
    "wagloop": ("wagloop.json", "0.1.0"),
    "sapsong": ("sapsong.json", "0.1.0"),
    "roastday": ("roastday.json", "0.1.0"),
    "mintmark": ("mintmark.json", "0.1.0"),
    "flarerise": ("flarerise.json", "0.1.0"),
    "snowmarch": ("snowmarch.json", "0.1.0"),
    "jamdrop": ("jamdrop.json", "0.1.0"),
    "fossilview": ("fossilview.json", "0.1.0"),
    "newsline": ("newsline.json", "0.1.0"),
    "nutwhirl": ("nutwhirl.json", "0.1.0"),
    "shellrock": ("shellrock.json", "0.1.0"),
    "summerpour": ("summerpour.json", "0.1.0"),
    "hooptap": ("hooptap.json", "0.1.0"),
    "dripwax": ("dripwax.json", "0.1.0"),
    "liftarm": ("liftarm.json", "0.1.0"),
    "redpennant": ("redpennant.json", "0.1.0"),
    "hatpop": ("hatpop.json", "0.1.0"),
    "peckyard": ("peckyard.json", "0.1.0"),
    "kiwirun": ("kiwirun.json", "0.1.0"),
    "cupcheer": ("cupcheer.json", "0.1.0"),
    "ventpulse": ("ventpulse.json", "0.1.0"),
    "pandachew": ("pandachew.json", "0.1.0"),
    "rubyjuice": ("rubyjuice.json", "0.1.0"),
    "puttshot": ("puttshot.json", "0.1.0"),
    "houndwag": ("houndwag.json", "0.1.0"),
    "cycadhatch": ("cycadhatch.json", "0.1.0"),
    "lagoontide": ("lagoontide.json", "0.1.0"),
    "orbitblink": ("orbitblink.json", "0.1.0"),
    "liftlight": ("liftlight.json", "0.1.0"),
    "botcharge": ("botcharge.json", "0.1.0"),
    "curbflip": ("curbflip.json", "0.1.0"),
    "sporepop": ("sporepop.json", "0.1.0"),
    "lunascan": ("lunascan.json", "0.1.0"),
    "blinkbook": ("blinkbook.json", "0.1.0"),
    "plumefan": ("plumefan.json", "0.1.0"),
    "sonarring": ("sonarring.json", "0.1.0"),
    "burrowwink": ("burrowwink.json", "0.1.0"),
    "glintspin": ("glintspin.json", "0.1.0"),
    "listflag": ("listflag.json", "0.1.0"),
    "meltpot": ("meltpot.json", "0.1.0"),
    "fieldwind": ("fieldwind.json", "0.1.0"),
    "voltrail": ("voltrail.json", "0.1.0"),
    "berrylane": ("berrylane.json", "0.1.0"),
    "snowcut": ("snowcut.json", "0.1.0"),
    "deepweir": ("deepweir.json", "0.1.0"),
    "skychain": ("skychain.json", "0.1.0"),
    "taxiglow": ("taxiglow.json", "0.1.0"),
    "otterloot": ("otterloot.json", "0.1.0"),
    "featherpost": ("featherpost.json", "0.1.0"),
    "lumencut": ("lumencut.json", "0.1.0"),
    "otterbend": ("otterbend.json", "0.1.0"),
    "leafhold": ("leafhold.json", "0.1.0"),
    "duskseal": ("duskseal.json", "0.1.0"),
    "mallcard": ("mallcard.json", "0.1.0"),
    "divepanel": ("divepanel.json", "0.1.0"),
    "saltstar": ("saltstar.json", "0.1.0"),
    "softskein": ("softskein.json", "0.1.0"),
    "broomjar": ("broomjar.json", "0.1.0"),
    "moonwork": ("moonwork.json", "0.1.0"),
    "finflow": ("finflow.json", "0.1.0"),
    "skyhaunt": ("skyhaunt.json", "0.1.0"),
    "nightkey": ("nightkey.json", "0.1.0"),
    "pourcrew": ("pourcrew.json", "0.1.0"),
    "tasselrun": ("tasselrun.json", "0.1.0"),
    "rinkrush": ("rinkrush.json", "0.1.0"),
    "coldrift": ("coldrift.json", "0.1.0"),
    "bogplank": ("bogplank.json", "0.1.0"),
    "sunkenroad": ("sunkenroad.json", "0.1.0"),
    "rootrail": ("rootrail.json", "0.1.0"),
    "servodash": ("servodash.json", "0.1.0"),
    "nibblenook": ("nibblenook.json", "0.1.0"),
    "runefall": ("runefall.json", "0.1.0"),
    "worklight": ("worklight.json", "0.1.0"),
    "harpbeat": ("harpbeat.json", "0.1.0"),
    "thorncamp": ("thorncamp.json", "0.1.0"),
    "runeveil": ("runeveil.json", "0.1.0"),
    "foamfall": ("foamfall.json", "0.1.0"),
    "signalbox": ("signalbox.json", "0.1.0"),
    "tradegust": ("tradegust.json", "0.1.0"),
    "breezepod": ("breezepod.json", "0.1.0"),
    "moorbell": ("moorbell.json", "0.1.0"),
    "ropewalk": ("ropewalk.json", "0.1.0"),
    "lambent": ("lambent.json", "0.1.0"),
    "drystack": ("drystack.json", "0.1.0"),
    "pawprint": ("pawprint.json", "0.1.0"),
    "slurpstrip": ("slurpstrip.json", "0.1.0"),
    "prayerchime": ("prayerchime.json", "0.1.0"),
    "pulsegrid": ("pulsegrid.json", "0.1.0"),
    "lureflight": ("lureflight.json", "0.1.0"),
    "shiftstep": ("shiftstep.json", "0.1.0"),
    "forgebeat": ("forgebeat.json", "0.1.0"),
    "dockdance": ("dockdance.json", "0.1.0"),
    "stardross": ("stardross.json", "0.1.0"),
    "racedash": ("racedash.json", "0.1.0"),
    "bunbeat": ("bunbeat.json", "0.1.0"),
    "leaflens": ("leaflens.json", "0.1.0"),
    "pistesign": ("pistesign.json", "0.1.0"),
    "canopycord": ("canopycord.json", "0.1.0"),
    "pisteturn": ("pisteturn.json", "0.1.0"),
    "spacebelt": ("spacebelt.json", "0.1.0"),
    "skycourse": ("skycourse.json", "0.1.0"),
    "reelcrop": ("reelcrop.json", "0.1.0"),
    "boughbeat": ("boughbeat.json", "0.1.0"),
    "pitpulse": ("pitpulse.json", "0.1.0"),
    "orbitfix": ("orbitfix.json", "0.1.0"),
    "budmail": ("budmail.json", "0.1.0"),
    "starpass": ("starpass.json", "0.1.0"),
    "finflag": ("finflag.json", "0.1.0"),
    "stubblelane": ("stubblelane.json", "0.1.0"),
    "mossletter": ("mossletter.json", "0.1.0"),
    "orbitchart": ("orbitchart.json", "0.1.0"),
    "reefrun": ("reefrun.json", "0.1.0"),
    "inkfolio": ("inkfolio.json", "0.1.0"),
    "chimeday": ("chimeday.json", "0.1.0"),
    "forkbeat": ("forkbeat.json", "0.1.0"),
    "seahex": ("seahex.json", "0.1.0"),
    "springtask": ("springtask.json", "0.1.0"),
    "leafloop": ("leafloop.json", "0.1.0"),
    "quillpath": ("quillpath.json", "0.1.0"),
    "brassmesh": ("brassmesh.json", "0.1.0"),
    "stockpath": ("stockpath.json", "0.1.0"),
    "spookfair": ("spookfair.json", "0.1.0"),
    "frillfind": ("frillfind.json", "0.1.0"),
    "powerhit": ("powerhit.json", "0.1.0"),
    "patchrail": ("patchrail.json", "0.1.0"),
    "dinospoor": ("dinospoor.json", "0.1.0"),
    "beamgrid": ("beamgrid.json", "0.1.0"),
    "quayspin": ("quayspin.json", "0.1.0"),
    "swanbow": ("swanbow.json", "0.1.0"),
    "tankview": ("tankview.json", "0.1.0"),
    "reedjam": ("reedjam.json", "0.1.0"),
    "sunpulse": ("sunpulse.json", "0.1.0"),
    "skyplank": ("skyplank.json", "0.1.0"),
    "reefwall": ("reefwall.json", "0.1.0"),
    "lotuswalk": ("lotuswalk.json", "0.1.0"),
    "sunbus": ("sunbus.json", "0.1.0"),
    "roseglass": ("roseglass.json", "0.1.0"),
    "mesasun": ("mesasun.json", "0.1.0"),
    "postrobe": ("postrobe.json", "0.1.0"),
    "ramcycle": ("ramcycle.json", "0.1.0"),
    "hisspool": ("hisspool.json", "0.1.0"),
    "thornbud": ("thornbud.json", "0.1.0"),
    "steamveil": ("steamveil.json", "0.1.0"),
    "wildcurse": ("wildcurse.json", "0.1.0"),
    "menufocus": ("menufocus.json", "0.1.0"),
    "abbeyclay": ("abbeyclay.json", "0.1.0"),
    "loomtrim": ("loomtrim.json", "0.1.0"),
    "decksteel": ("decksteel.json", "0.1.0"),
    "calcirock": ("calcirock.json", "0.1.0"),
    "mourning": ("mourning.json", "0.1.0"),
    "saffronpot": ("saffronpot.json", "0.1.0"),
    "waxlace": ("waxlace.json", "0.1.0"),
    "vellumshop": ("vellumshop.json", "0.1.0"),
    "farecard": ("farecard.json", "0.1.0"),
    "puffinpin": ("puffinpin.json", "0.1.0"),
    "fjordflag": ("fjordflag.json", "0.1.0"),
    "wakefoam": ("wakefoam.json", "0.1.0"),
    "trackpulse": ("trackpulse.json", "0.1.0"),
    "inkspell": ("inkspell.json", "0.1.0"),
    "apiarydance": ("apiarydance.json", "0.1.0"),
    "lanternpier": ("lanternpier.json", "0.1.0"),
    "bookmaze": ("bookmaze.json", "0.1.0"),
    "pollenbend": ("pollenbend.json", "0.1.0"),
    "coppertram": ("coppertram.json", "0.1.0"),
    "copperwort": ("copperwort.json", "0.1.0"),
    "shoesign": ("shoesign.json", "0.1.0"),
    "pondsong": ("pondsong.json", "0.1.0"),
    "wingglass": ("wingglass.json", "0.1.0"),
    "goldpollen": ("goldpollen.json", "0.1.0"),
    "flockfeed": ("flockfeed.json", "0.1.0"),
    "retortfire": ("retortfire.json", "0.1.0"),
    "stablebell": ("stablebell.json", "0.1.0"),
    "fenlight": ("fenlight.json", "0.1.0"),
    "silkhalo": ("silkhalo.json", "0.1.0"),
    "copperflow": ("copperflow.json", "0.1.0"),
    "coachyard": ("coachyard.json", "0.1.0"),
    "rushway": ("rushway.json", "0.1.0"),
    "wingpath": ("wingpath.json", "0.1.0"),
    "sealwake": ("sealwake.json", "0.1.0"),
    "pinkwind": ("pinkwind.json", "0.1.0"),
    "saffronwind": ("saffronwind.json", "0.1.0"),
    "meadowmarch": ("meadowmarch.json", "0.1.0"),
    "frostsurf": ("frostsurf.json", "0.1.0"),
    "petalrain": ("petalrain.json", "0.1.0"),
    "crocusspring": ("crocusspring.json", "0.1.0"),
    "grassrun": ("grassrun.json", "0.1.0"),
    "icefault": ("icefault.json", "0.1.0"),
    "cherrystone": ("cherrystone.json", "0.1.0"),
    "lostpage": ("lostpage.json", "0.1.0"),
    "airchord": ("airchord.json", "0.1.0"),
    "lotlight": ("lotlight.json", "0.1.0"),
    "nutcrack": ("nutcrack.json", "0.1.0"),
    "tidegate": ("tidegate.json", "0.1.0"),
    "skyspan": ("skyspan.json", "0.1.0"),
    "neonlane": ("neonlane.json", "0.1.0"),
    "oaklink": ("oaklink.json", "0.1.0"),
    "tidecipher": ("tidecipher.json", "0.1.0"),
    "windchord": ("windchord.json", "0.1.0"),
    "reelpad": ("reelpad.json", "0.1.0"),
    "acornhop": ("acornhop.json", "0.1.0"),
    "sungrape": ("sungrape.json", "0.1.0"),
    "ribbonvalse": ("ribbonvalse.json", "0.1.0"),
    "shellsprint": ("shellsprint.json", "0.1.0"),
    "chillcone": ("chillcone.json", "0.1.0"),
    "vineline": ("vineline.json", "0.1.0"),
    "rubyrunner": ("rubyrunner.json", "0.1.0"),
    "tidefoam": ("tidefoam.json", "0.1.0"),
    "mintaisle": ("mintaisle.json", "0.1.0"),
    "winerywind": ("winerywind.json", "0.1.0"),
    "waltzlight": ("waltzlight.json", "0.1.0"),
    "tidalstep": ("tidalstep.json", "0.1.0"),
    "sodafizz": ("sodafizz.json", "0.1.0"),
    "bushtrail": ("bushtrail.json", "0.1.0"),
    "tallycoin": ("tallycoin.json", "0.1.0"),
    "seavolt": ("seavolt.json", "0.1.0"),
    "hearthwing": ("hearthwing.json", "0.1.0"),
    "mapquay": ("mapquay.json", "0.1.0"),
    "gumtrail": ("gumtrail.json", "0.1.0"),
    "vaultband": ("vaultband.json", "0.1.0"),
    "seaexport": ("seaexport.json", "0.1.0"),
    "coalflight": ("coalflight.json", "0.1.0"),
    "inking": ("inking.json", "0.1.0"),
    "bushdance": ("bushdance.json", "0.1.0"),
    "tallies": ("tallies.json", "0.1.0"),
    "windwatch": ("windwatch.json", "0.1.0"),
    "fireplume": ("fireplume.json", "0.1.0"),
    "mapmarks": ("mapmarks.json", "0.1.0"),
    "riftlife": ("riftlife.json", "0.1.0"),
    "pinknest": ("pinknest.json", "0.1.0"),
    "airsign": ("airsign.json", "0.1.0"),
    "hotrift": ("hotrift.json", "0.1.0"),
    "bellreef": ("bellreef.json", "0.1.0"),
    "mudflat": ("mudflat.json", "0.1.0"),
    "piersign": ("piersign.json", "0.1.0"),
    "heatwave": ("heatwave.json", "0.1.0"),
    "driftbell": ("driftbell.json", "0.1.0"),
    "flockstep": ("flockstep.json", "0.1.0"),
    "skytaxi": ("skytaxi.json", "0.1.0"),
    "pinwheel": ("pinwheel.json", "0.1.0"),
    "fangcrest": ("fangcrest.json", "0.1.0"),
    "soakfruit": ("soakfruit.json", "0.1.0"),
    "threadway": ("threadway.json", "0.1.0"),
    "garnetrun": ("garnetrun.json", "0.1.0"),
    "wingpipe": ("wingpipe.json", "0.1.0"),
    "bathrun": ("bathrun.json", "0.1.0"),
    "quiltplay": ("quiltplay.json", "0.1.0"),
    "veillight": ("veillight.json", "0.1.0"),
    "batroost": ("batroost.json", "0.1.0"),
    "spafoam": ("spafoam.json", "0.1.0"),
    "bullseye": ("bullseye.json", "0.1.0"),
    "dojostar": ("dojostar.json", "0.1.0"),
    "skaterink": ("skaterink.json", "0.1.0"),
    "targetlane": ("targetlane.json", "0.1.0"),
    "matseam": ("matseam.json", "0.1.0"),
    "iceribbon": ("iceribbon.json", "0.1.0"),
    "crowdpath": ("crowdpath.json", "0.1.0"),
    "arrowmark": ("arrowmark.json", "0.1.0"),
    "formstep": ("formstep.json", "0.1.0"),
    "bladeglint": ("bladeglint.json", "0.1.0"),
    "crowdcheer": ("crowdcheer.json", "0.1.0"),
    "crowpen": ("crowpen.json", "0.1.0"),
    "liftpanel": ("liftpanel.json", "0.1.0"),
    "saltspur": ("saltspur.json", "0.1.0"),
    "dunetrace": ("dunetrace.json", "0.1.0"),
    "pearbell": ("pearbell.json", "0.1.0"),
    "embergrid": ("embergrid.json", "0.1.0"),
    "glazewick": ("glazewick.json", "0.1.0"),
    "prismcourt": ("prismcourt.json", "0.1.0"),
    "runlet": ("runlet.json", "0.1.0"),
    "sedgeway": ("sedgeway.json", "0.1.0"),
    "moorcut": ("moorcut.json", "0.1.0"),
    "turfhold": ("turfhold.json", "0.1.0"),
    "postroom": ("postroom.json", "0.1.0"),
    "maplesap": ("maplesap.json", "0.1.0"),
    "couriers": ("couriers.json", "0.1.0"),
    "forgehall": ("forgehall.json", "0.1.0"),
    "parcelmill": ("parcelmill.json", "0.1.0"),
    "oretram": ("oretram.json", "0.1.0"),
    "cutbank": ("cutbank.json", "0.1.0"),
    "graftshop": ("graftshop.json", "0.1.0"),
    "fruitforms": ("fruitforms.json", "0.1.0"),
    "fulling": ("fulling.json", "0.1.0"),
    "tenter": ("tenter.json", "0.1.0"),
    "crossrotor": ("crossrotor.json", "0.1.0"),
    "burial": ("burial.json", "0.1.0"),
    "dropoff": ("dropoff.json", "0.1.0"),
    "recovery": ("recovery.json", "0.1.0"),
    "lockhouse": ("lockhouse.json", "0.1.0"),
    "watchroom": ("watchroom.json", "0.1.0"),
    "berth": ("berth.json", "0.1.0"),
    "buffetcar": ("buffetcar.json", "0.1.0"),
    "skyfair": ("skyfair.json", "0.1.0"),
    "windshop": ("windshop.json", "0.1.0"),
    "waxworks": ("waxworks.json", "0.1.0"),
    "wickhall": ("wickhall.json", "0.1.0"),
    "hazelwood": ("hazelwood.json", "0.1.0"),
    "wattle": ("wattle.json", "0.1.0"),
    "highwater": ("highwater.json", "0.1.0"),
    "siltworks": ("siltworks.json", "0.1.0"),
    "sandcourt": ("sandcourt.json", "0.1.0"),
    "courtguest": ("courtguest.json", "0.1.0"),
    "halfpark": ("halfpark.json", "0.1.0"),
    "benchline": ("benchline.json", "0.1.0"),
    "podgrove": ("podgrove.json", "0.1.0"),
    "beanrise": ("beanrise.json", "0.1.0"),
    "runehall": ("runehall.json", "0.1.0"),
    "keyglyph": ("keyglyph.json", "0.1.0"),
    "curbloop": ("curbloop.json", "0.1.0"),
    "walklight": ("walklight.json", "0.1.0"),
    "briarwalk": ("briarwalk.json", "0.1.0"),
    "petalshop": ("petalshop.json", "0.1.0"),
    "balmward": ("balmward.json", "0.1.0"),
    "wardlinen": ("wardlinen.json", "0.1.0"),
    "skyturf": ("skyturf.json", "0.1.0"),
    "windhaul": ("windhaul.json", "0.1.0"),
    "rimehall": ("rimehall.json", "0.1.0"),
    "frostseat": ("frostseat.json", "0.1.0"),
    "pitaya": ("pitaya.json", "0.1.0"),
    "moonbrush": ("moonbrush.json", "0.1.0"),
    "ironwrit": ("ironwrit.json", "0.1.0"),
    "gaolpost": ("gaolpost.json", "0.1.0"),
    "cogpets": ("cogpets.json", "0.1.0"),
    "springcase": ("springcase.json", "0.1.0"),
    "pupdash": ("pupdash.json", "0.1.0"),
    "trialtent": ("trialtent.json", "0.1.0"),
    "sapgrove": ("sapgrove.json", "0.1.0"),
    "boilhouse": ("boilhouse.json", "0.1.0"),
    "cherryslope": ("cherryslope.json", "0.1.0"),
    "beanwheel": ("beanwheel.json", "0.1.0"),
    "crownstone": ("crownstone.json", "0.1.0"),
    "diescale": ("diescale.json", "0.1.0"),
    "skyrally": ("skyrally.json", "0.1.0"),
    "windcrew": ("windcrew.json", "0.1.0"),
    "australis": ("australis.json", "0.1.0"),
    "pebbleice": ("pebbleice.json", "0.1.0"),
    "blushrow": ("blushrow.json", "0.1.0"),
    "jamleaf": ("jamleaf.json", "0.1.0"),
    "stratavault": ("stratavault.json", "0.1.0"),
    "bonemount": ("bonemount.json", "0.1.0"),
    "onair": ("onair.json", "0.1.0"),
    "uplinkvan": ("uplinkvan.json", "0.1.0"),
    "cupule": ("cupule.json", "0.1.0"),
    "capnook": ("capnook.json", "0.1.0"),
    "embernest": ("embernest.json", "0.1.0"),
    "whelpwing": ("whelpwing.json", "0.1.0"),
    "sunrind": ("sunrind.json", "0.1.0"),
    "coolzest": ("coolzest.json", "0.1.0"),
    "driftboom": ("driftboom.json", "0.1.0"),
    "hoopfire": ("hoopfire.json", "0.1.0"),
    "waxvault": ("waxvault.json", "0.1.0"),
    "waxguard": ("waxguard.json", "0.1.0"),
    "baydeck": ("baydeck.json", "0.1.0"),
    "curbfleet": ("curbfleet.json", "0.1.0"),
    "keelcove": ("keelcove.json", "0.1.0"),
    "chartberth": ("chartberth.json", "0.1.0"),
    "velvetmoon": ("velvetmoon.json", "0.1.0"),
    "trickbox": ("trickbox.json", "0.1.0"),
    "cluckyard": ("cluckyard.json", "0.1.0"),
    "farmflock": ("farmflock.json", "0.1.0"),
    "kiwivine": ("kiwivine.json", "0.1.0"),
    "fruitgrade": ("fruitgrade.json", "0.1.0"),
    "feasttent": ("feasttent.json", "0.1.0"),
    "feastware": ("feastware.json", "0.1.0"),
    "slagvault": ("slagvault.json", "0.1.0"),
    "slaggolem": ("slaggolem.json", "0.1.0"),
    "pandapark": ("pandapark.json", "0.1.0"),
    "pandakin": ("pandakin.json", "0.1.0"),
    "redcrown": ("redcrown.json", "0.1.0"),
    "rubypress": ("rubypress.json", "0.1.0"),
    "puttgreen": ("puttgreen.json", "0.1.0"),
    "puttgate": ("puttgate.json", "0.1.0"),
    "houndyard": ("houndyard.json", "0.1.0"),
    "houndpack": ("houndpack.json", "0.1.0"),
    "cycadvale": ("cycadvale.json", "0.1.0"),
    "blockdino": ("blockdino.json", "0.1.0"),
    "lagoonwalk": ("lagoonwalk.json", "0.1.0"),
    "lagoonboat": ("lagoonboat.json", "0.1.0"),
    "bloomware": ("bloomware.json", "0.1.0"),
    "tapestore": ("tapestore.json", "0.1.0"),
    "fruitmarch": ("fruitmarch.json", "0.1.0"),
    "orbitgate": ("orbitgate.json", "0.1.0"),
    "orbitfleet": ("orbitfleet.json", "0.1.0"),
    "glassrise": ("glassrise.json", "0.1.0"),
    "atriumdesk": ("atriumdesk.json", "0.1.0"),
    "botbay": ("botbay.json", "0.1.0"),
    "portbots": ("portbots.json", "0.1.0"),
    "foodwheels": ("foodwheels.json", "0.1.0"),
    "curbcrew": ("curbcrew.json", "0.1.0"),
    "xenobloom": ("xenobloom.json", "0.1.0"),
    "xenobeast": ("xenobeast.json", "0.1.0"),
    "lunardome": ("lunardome.json", "0.1.0"),
    "moonbuggy": ("moonbuggy.json", "0.1.0"),
    "deskfang": ("deskfang.json", "0.1.0"),
    "pupilpod": ("pupilpod.json", "0.1.0"),
    "plumegate": ("plumegate.json", "0.1.0"),
    "plumebird": ("plumebird.json", "0.1.0"),
    "brinegrid": ("brinegrid.json", "0.1.0"),
    "depthcrew": ("depthcrew.json", "0.1.0"),
    "mossden": ("mossden.json", "0.1.0"),
    "cloverkin": ("cloverkin.json", "0.1.0"),
    "glowrink": ("glowrink.json", "0.1.0"),
    "glidesquad": ("glidesquad.json", "0.1.0"),
    "crestguard": ("crestguard.json", "0.1.0"),
    "crestmount": ("crestmount.json", "0.1.0"),
    "fudgevault": ("fudgevault.json", "0.1.0"),
    "trufflekin": ("trufflekin.json", "0.1.0"),
    "grassstrip": ("grassstrip.json", "0.1.0"),
    "cropwings": ("cropwings.json", "0.1.0"),
    "nightquay": ("nightquay.json", "0.1.0"),
    "wakejet": ("wakejet.json", "0.1.0"),
    "reedlodge": ("reedlodge.json", "0.1.0"),
    "brookpaws": ("brookpaws.json", "0.1.0"),
    "boughfort": ("boughfort.json", "0.1.0"),
    "hootwatch": ("hootwatch.json", "0.1.0"),
    "sunglyph": ("sunglyph.json", "0.1.0"),
    "gemcarapace": ("gemcarapace.json", "0.1.0"),
    "mallbay": ("mallbay.json", "0.1.0"),
    "tailorline": ("tailorline.json", "0.1.0"),
    "trenchlab": ("trenchlab.json", "0.1.0"),
    "finpod": ("finpod.json", "0.1.0"),
    "shellcove": ("shellcove.json", "0.1.0"),
    "tinyfins": ("tinyfins.json", "0.1.0"),
    "fleecemead": ("fleecemead.json", "0.1.0"),
    "tuftfolk": ("tuftfolk.json", "0.1.0"),
    "moonbrew": ("moonbrew.json", "0.1.0"),
    "purrward": ("purrward.json", "0.1.0"),
    "motorcourt": ("motorcourt.json", "0.1.0"),
    "mintroom": ("mintroom.json", "0.1.0"),
    "blockfleet": ("blockfleet.json", "0.1.0"),
    "pouryard": ("pouryard.json", "0.1.0"),
    "dunekin": ("dunekin.json", "0.1.0"),
    "dyecamp": ("dyecamp.json", "0.1.0"),
    "frostline": ("frostline.json", "0.1.0"),
    "puckclub": ("puckclub.json", "0.1.0"),
    "ironstep": ("ironstep.json", "0.1.0"),
    "hangarbay": ("hangarbay.json", "0.1.0"),
    "thimbleton": ("thimbleton.json", "0.1.0"),
    "crumbfolk": ("crumbfolk.json", "0.1.0"),
    "runekeep": ("runekeep.json", "0.1.0"),
    "coreguard": ("coreguard.json", "0.1.0"),
    "streetcare": ("streetcare.json", "0.1.0"),
    "bayworks": ("bayworks.json", "0.1.0"),
    "courtband": ("courtband.json", "0.1.0"),
    "songaisle": ("songaisle.json", "0.1.0"),
    "plainstride": ("plainstride.json", "0.1.0"),
    "grasshunt": ("grasshunt.json", "0.1.0"),
    "saltwing": ("saltwing.json", "0.1.0"),
    "tidecourt": ("tidecourt.json", "0.1.0"),
    "mistfluke": ("mistfluke.json", "0.1.0"),
    "cloudstead": ("cloudstead.json", "0.1.0"),
    "brackenfold": ("brackenfold.json", "0.1.0"),
    "heatherlea": ("heatherlea.json", "0.1.0"),
    "nightsplice": ("nightsplice.json", "0.1.0"),
    "dashcrew": ("dashcrew.json", "0.1.0"),
    "windvow": ("windvow.json", "0.1.0"),
    "mossward": ("mossward.json", "0.1.0"),
    "sirenline": ("sirenline.json", "0.1.0"),
    "scanbay": ("scanbay.json", "0.1.0"),
    "highstoop": ("highstoop.json", "0.1.0"),
    "mewsward": ("mewsward.json", "0.1.0"),
    "oregate": ("oregate.json", "0.1.0"),
    "rockhaul": ("rockhaul.json", "0.1.0"),
    "flaretail": ("flaretail.json", "0.1.0"),
    "loopcloud": ("loopcloud.json", "0.1.0"),
    "crumbkin": ("crumbkin.json", "0.1.0"),
    "hearthloaf": ("hearthloaf.json", "0.1.0"),
    "vinekin": ("vinekin.json", "0.1.0"),
    "perchpost": ("perchpost.json", "0.1.0"),
    "powdertread": ("powdertread.json", "0.1.0"),
    "poleslope": ("poleslope.json", "0.1.0"),
    "fieldgear": ("fieldgear.json", "0.1.0"),
    "grainrise": ("grainrise.json", "0.1.0"),
    "budhome": ("budhome.json", "0.1.0"),
    "seedwing": ("seedwing.json", "0.1.0"),
    "skyseat": ("skyseat.json", "0.1.0"),
    "orbitshow": ("orbitshow.json", "0.1.0"),
    "finmate": ("finmate.json", "0.1.0"),
    "bootybay": ("bootybay.json", "0.1.0"),
    "quillhall": ("quillhall.json", "0.1.0"),
    "vellumkin": ("vellumkin.json", "0.1.0"),
    "tickspire": ("tickspire.json", "0.1.0"),
    "brassbeak": ("brassbeak.json", "0.1.0"),
    "forkhaul": ("forkhaul.json", "0.1.0"),
    "crateyard": ("crateyard.json", "0.1.0"),
    "gourdglow": ("gourdglow.json", "0.1.0"),
    "sheetfolk": ("sheetfolk.json", "0.1.0"),
    "frillpark": ("frillpark.json", "0.1.0"),
    "rangerbug": ("rangerbug.json", "0.1.0"),
    "prismyard": ("prismyard.json", "0.1.0"),
    "tagteam": ("tagteam.json", "0.1.0"),
    "windquay": ("windquay.json", "0.1.0"),
    "cloudsail": ("cloudsail.json", "0.1.0"),
    "swanstage": ("swanstage.json", "0.1.0"),
    "swanstep": ("swanstep.json", "0.1.0"),
    "reefhall": ("reefhall.json", "0.1.0"),
    "finpool": ("finpool.json", "0.1.0"),
    "lilygig": ("lilygig.json", "0.1.0"),
    "croakcrew": ("croakcrew.json", "0.1.0"),
    "sunstation": ("sunstation.json", "0.1.0"),
    "voltcrew": ("voltcrew.json", "0.1.0"),
    "sunconvoy": ("sunconvoy.json", "0.1.0"),
    "vaultarch": ("vaultarch.json", "0.1.0"),
    "vesperwing": ("vesperwing.json", "0.1.0"),
    "windmesa": ("windmesa.json", "0.1.0"),
    "sandbloom": ("sandbloom.json", "0.1.0"),
    "postpin": ("postpin.json", "0.1.0"),
    "giftwrap": ("giftwrap.json", "0.1.0"),
    "ramworks": ("ramworks.json", "0.1.0"),
    "junkbin": ("junkbin.json", "0.1.0"),
    "steamrim": ("steamrim.json", "0.1.0"),
    "heatfin": ("heatfin.json", "0.1.0"),
    "thorncourt": ("thorncourt.json", "0.1.0"),
    "moonpetal": ("moonpetal.json", "0.1.0"),
    "vaultsleep": ("vaultsleep.json", "0.1.0"),
    "nightwatch": ("nightwatch.json", "0.1.0"),
    "spicegate": ("spicegate.json", "0.1.0"),
    "dunekit": ("dunekit.json", "0.1.0"),
    "waxcote": ("waxcote.json", "0.1.0"),
    "honeynook": ("honeynook.json", "0.1.0"),
    "foliofront": ("foliofront.json", "0.1.0"),
    "quillcase": ("quillcase.json", "0.1.0"),
    "railshift": ("railshift.json", "0.1.0"),
    "tramway": ("tramway.json", "0.1.0"),
    "basaltbay": ("basaltbay.json", "0.1.0"),
    "aeriecliff": ("aeriecliff.json", "0.1.0"),
    "redstilt": ("redstilt.json", "0.1.0"),
    "drycod": ("drycod.json", "0.1.0"),
    "vitriol": ("vitriol.json", "0.1.0"),
    "alembics": ("alembics.json", "0.1.0"),
    "bridlearch": ("bridlearch.json", "0.1.0"),
    "saddletree": ("saddletree.json", "0.1.0"),
    "moonfen": ("moonfen.json", "0.1.0"),
    "reedcall": ("reedcall.json", "0.1.0"),
    "nightspire": ("nightspire.json", "0.1.0"),
    "glassmoth": ("glassmoth.json", "0.1.0"),
    "crocusrow": ("crocusrow.json", "0.1.0"),
    "stigmatray": ("stigmatray.json", "0.1.0"),
    "goosegreen": ("goosegreen.json", "0.1.0"),
    "downflock": ("downflock.json", "0.1.0"),
    "bluefloe": ("bluefloe.json", "0.1.0"),
    "sealbank": ("sealbank.json", "0.1.0"),
    "petalwalk": ("petalwalk.json", "0.1.0"),
    "pinkbough": ("pinkbough.json", "0.1.0"),
    "tidevault": ("tidevault.json", "0.1.0"),
    "brineseal": ("brineseal.json", "0.1.0"),
    "skycarve": ("skycarve.json", "0.1.0"),
    "chordkite": ("chordkite.json", "0.1.0"),
    "starparking": ("starparking.json", "0.1.0"),
    "tailchrome": ("tailchrome.json", "0.1.0"),
    "nutbridge": ("nutbridge.json", "0.1.0"),
    "tufttail": ("tufttail.json", "0.1.0"),
    "vinebend": ("vinebend.json", "0.1.0"),
    "raisinrack": ("raisinrack.json", "0.1.0"),
    "masquehall": ("masquehall.json", "0.1.0"),
    "velvetstep": ("velvetstep.json", "0.1.0"),
    "spiraltide": ("spiraltide.json", "0.1.0"),
    "pinchwalk": ("pinchwalk.json", "0.1.0"),
    "sodaparlor": ("sodaparlor.json", "0.1.0"),
    "scooptop": ("scooptop.json", "0.1.0"),
    "gumtree": ("gumtree.json", "0.1.0"),
    "gumjoey": ("gumjoey.json", "0.1.0"),
    "goldbay": ("goldbay.json", "0.1.0"),
    "goldledger": ("goldledger.json", "0.1.0"),
    "galegrid": ("galegrid.json", "0.1.0"),
    "galefleet": ("galefleet.json", "0.1.0"),
    "sunperch": ("sunperch.json", "0.1.0"),
    "sunbird": ("sunbird.json", "0.1.0"),
    "quillhouse": ("quillhouse.json", "0.1.0"),
    "quillchart": ("quillchart.json", "0.1.0"),
    "blacksmoke": ("blacksmoke.json", "0.1.0"),
    "silkbell": ("silkbell.json", "0.1.0"),
    "pinkwater": ("pinkwater.json", "0.1.0"),
    "sievebill": ("sievebill.json", "0.1.0"),
    "floatport": ("floatport.json", "0.1.0"),
    "winglake": ("winglake.json", "0.1.0"),
    "quiltden": ("quiltden.json", "0.1.0"),
    "pincurl": ("pincurl.json", "0.1.0"),
    "duskcourt": ("duskcourt.json", "0.1.0"),
    "nightvelvet": ("nightvelvet.json", "0.1.0"),
    "orangebath": ("orangebath.json", "0.1.0"),
    "capycove": ("capycove.json", "0.1.0"),
    "arrowgreen": ("arrowgreen.json", "0.1.0"),
    "yewbow": ("yewbow.json", "0.1.0"),
    "cedarmat": ("cedarmat.json", "0.1.0"),
    "blackbelt": ("blackbelt.json", "0.1.0"),
    "froststage": ("froststage.json", "0.1.0"),
    "spiralpair": ("spiralpair.json", "0.1.0"),
    "plantbay": ("plantbay.json", "0.1.0"),
    "keephex": ("keephex.json", "0.1.0"),
    "liftjaw": ("liftjaw.json", "0.1.0"),
    "yardlift": ("yardlift.json", "0.1.0"),
    "snowlab": ("snowlab.json", "0.1.0"),
    "galeprobe": ("galeprobe.json", "0.1.0"),
    "grainhex": ("grainhex.json", "0.1.0"),
    "guildhex": ("guildhex.json", "0.1.0"),
    "riverhex": ("riverhex.json", "0.1.0"),
    "ridgehex": ("ridgehex.json", "0.1.0"),
    "fanbank": ("fanbank.json", "0.1.0"),
    "shellfin": ("shellfin.json", "0.1.0"),
    "pearldome": ("pearldome.json", "0.1.0"),
    "wreckchoir": ("wreckchoir.json", "0.1.0"),
    "dunemouth": ("dunemouth.json", "0.1.0"),
    "scentstall": ("scentstall.json", "0.1.0"),
    "coalcoil": ("coalcoil.json", "0.1.0"),
    "resinrow": ("resinrow.json", "0.1.0"),
    "skyplume": ("skyplume.json", "0.1.0"),
    "galeperch": ("galeperch.json", "0.1.0"),
    "crownclaw": ("crownclaw.json", "0.1.0"),
    "metrojet": ("metrojet.json", "0.1.0"),
    "mawfen": ("mawfen.json", "0.1.0"),
    "loopliner": ("loopliner.json", "0.1.0"),
    "skygirder": ("skygirder.json", "0.1.0"),
    "briarjaw": ("briarjaw.json", "0.1.0"),
    "dewsnare": ("dewsnare.json", "0.1.0"),
    "jarvine": ("jarvine.json", "0.1.0"),
    "brassguest": ("brassguest.json", "0.1.0"),
    "dillhouse": ("dillhouse.json", "0.1.0"),
    "tendrilrow": ("tendrilrow.json", "0.1.0"),
    "velvetkey": ("velvetkey.json", "0.1.0"),
    "fancrest": ("fancrest.json", "0.1.0"),
    "reedgable": ("reedgable.json", "0.1.0"),
    "clayhive": ("clayhive.json", "0.1.0"),
    "hazelbend": ("hazelbend.json", "0.1.0"),
    "bowhall": ("bowhall.json", "0.1.0"),
    "cloverow": ("cloverow.json", "0.1.0"),
    "pawpost": ("pawpost.json", "0.1.0"),
    "surfwalk": ("surfwalk.json", "0.1.0"),
    "sapburrow": ("sapburrow.json", "0.1.0"),
    "leafraid": ("leafraid.json", "0.1.0"),
    "barkmill": ("barkmill.json", "0.1.0"),
    "emberseed": ("emberseed.json", "0.1.0"),
    "datewell": ("datewell.json", "0.1.0"),
    "fangroom": ("fangroom.json", "0.1.0"),
    "tessera": ("tessera.json", "0.1.0"),
    "pawstation": ("pawstation.json", "0.1.0"),
    "froststride": ("froststride.json", "0.1.0"),
    "finwax": ("finwax.json", "0.1.0"),
    "tidestrip": ("tidestrip.json", "0.1.0"),
    "fenlit": ("fenlit.json", "0.1.0"),
    "squashbell": ("squashbell.json", "0.1.0"),
    "croproot": ("croproot.json", "0.1.0"),
    "ringrill": ("ringrill.json", "0.1.0"),
    "dateloom": ("dateloom.json", "0.1.0"),
    "crookguest": ("crookguest.json", "0.1.0"),
    "bitewood": ("bitewood.json", "0.1.0"),
    "shellstride": ("shellstride.json", "0.1.0"),
    "tariffway": ("tariffway.json", "0.1.0"),
    "knotcourt": ("knotcourt.json", "0.1.0"),
    "chipglaze": ("chipglaze.json", "0.1.0"),
    "webglen": ("webglen.json", "0.1.0"),
    "glimmerfen": ("glimmerfen.json", "0.1.0"),
    "kneewater": ("kneewater.json", "0.1.0"),
    "racketrow": ("racketrow.json", "0.1.0"),
    "squashway": ("squashway.json", "0.1.0"),
    "washwheel": ("washwheel.json", "0.1.0"),
    "bankroot": ("bankroot.json", "0.1.0"),
    "ridgecrop": ("ridgecrop.json", "0.1.0"),
    "violetbay": ("violetbay.json", "0.1.0"),
    "foxwake": ("foxwake.json", "0.1.0"),
    "mossrein": ("mossrein.json", "0.1.0"),
    "trailhorn": ("trailhorn.json", "0.1.0"),
    "dutywick": ("dutywick.json", "0.1.0"),
    "tollstone": ("tollstone.json", "0.1.0"),
    "snareway": ("snareway.json", "0.1.0"),
    "orbsilk": ("orbsilk.json", "0.1.0"),
    "burrgold": ("burrgold.json", "0.1.0"),
    "slagrow": ("slagrow.json", "0.1.0"),
    "kickline": ("kickline.json", "0.1.0"),
    "vacrow": ("vacrow.json", "0.1.0"),
    "jetlane": ("jetlane.json", "0.1.0"),
    "arborbend": ("arborbend.json", "0.1.0"),
    "vinebell": ("vinebell.json", "0.1.0"),
    "maskfire": ("maskfire.json", "0.1.0"),
    "finwake": ("finwake.json", "0.1.0"),
    "thimbleway": ("thimbleway.json", "0.1.0"),
    "shoretin": ("shoretin.json", "0.1.0"),
    "petalflight": ("petalflight.json", "0.1.0"),
    "nuthearth": ("nuthearth.json", "0.1.0"),
    "burrvale": ("burrvale.json", "0.1.0"),
    "castwheel": ("castwheel.json", "0.1.0"),
    "hammerdeep": ("hammerdeep.json", "0.1.0"),
    "deckfix": ("deckfix.json", "0.1.0"),
    "skatebolt": ("skatebolt.json", "0.1.0"),
    "garretglow": ("garretglow.json", "0.1.0"),
    "autumngate": ("autumngate.json", "0.1.0"),
    "brinetrace": ("brinetrace.json", "0.1.0"),
    "garbrow": ("garbrow.json", "0.1.0"),
    "hemshop": ("hemshop.json", "0.1.0"),
    "tideclaw": ("tideclaw.json", "0.1.0"),
    "mooncreel": ("mooncreel.json", "0.1.0"),
    "nectarglen": ("nectarglen.json", "0.1.0"),
    "flutterrest": ("flutterrest.json", "0.1.0"),
    "sparglow": ("sparglow.json", "0.1.0"),
    "twistfloor": ("twistfloor.json", "0.1.0"),
    "nutpost": ("nutpost.json", "0.1.0"),
    "eaveroom": ("eaveroom.json", "0.1.0"),
    "beambay": ("beambay.json", "0.1.0"),
    "rainsill": ("rainsill.json", "0.1.0"),
    "ginkgowalk": ("ginkgowalk.json", "0.1.0"),
    "sunvane": ("sunvane.json", "0.1.0"),
    "haliteway": ("haliteway.json", "0.1.0"),
    "coronetfair": ("coronetfair.json", "0.1.0"),
    "blushbog": ("blushbog.json", "0.1.0"),
    "prismveil": ("prismveil.json", "0.1.0"),
    "surveyorn": ("surveyorn.json", "0.1.0"),
    "gypslight": ("gypslight.json", "0.1.0"),
    "matyard": ("matyard.json", "0.1.0"),
    "vaultline": ("vaultline.json", "0.1.0"),
    "nutletter": ("nutletter.json", "0.1.0"),
    "catkinrail": ("catkinrail.json", "0.1.0"),
    "loomvale": ("loomvale.json", "0.1.0"),
    "hearthcap": ("hearthcap.json", "0.1.0"),
    "clayvista": ("clayvista.json", "0.1.0"),
    "crownwhirl": ("crownwhirl.json", "0.1.0"),
    "giltstride": ("giltstride.json", "0.1.0"),
    "crimsoncrate": ("crimsoncrate.json", "0.1.0"),
    "rubyfen": ("rubyfen.json", "0.1.0"),
    "vesperkey": ("vesperkey.json", "0.1.0"),
    "lumeniris": ("lumeniris.json", "0.1.0"),
    "softreel": ("softreel.json", "0.1.0"),
    "berryspindle": ("berryspindle.json", "0.1.0"),
    "ridespur": ("ridespur.json", "0.1.0"),
    "briarbell": ("briarbell.json", "0.1.0"),
    "pocketlane": ("pocketlane.json", "0.1.0"),
    "burloak": ("burloak.json", "0.1.0"),
    "mottlecap": ("mottlecap.json", "0.1.0"),
    "sunpalm": ("sunpalm.json", "0.1.0"),
    "ochrewell": ("ochrewell.json", "0.1.0"),
    "mintlock": ("mintlock.json", "0.1.0"),
    "mintway": ("mintway.json", "0.1.0"),
    "silkstitch": ("silkstitch.json", "0.1.0"),
    "duskvein": ("duskvein.json", "0.1.0"),
    "marchtent": ("marchtent.json", "0.1.0"),
    "bellheath": ("bellheath.json", "0.1.0"),
    "heatherhaul": ("heatherhaul.json", "0.1.0"),
    "cueclub": ("cueclub.json", "0.1.0"),
    "strikebay": ("strikebay.json", "0.1.0"),
    "rosehall": ("rosehall.json", "0.1.0"),
    "rosethread": ("rosethread.json", "0.1.0"),
    "driftbit": ("driftbit.json", "0.1.0"),
    "willripple": ("willripple.json", "0.1.0"),
    "frostjar": ("frostjar.json", "0.1.0"),
    "riftmouth": ("riftmouth.json", "0.1.0"),
    "nightspan": ("nightspan.json", "0.1.0"),
    "campquill": ("campquill.json", "0.1.0"),
    "rookfield": ("rookfield.json", "0.1.0"),
    "brassdeep": ("brassdeep.json", "0.1.0"),
    "goldcurrent": ("goldcurrent.json", "0.1.0"),
    "writdesk": ("writdesk.json", "0.1.0"),
    "cordpine": ("cordpine.json", "0.1.0"),
    "emberling": ("emberling.json", "0.1.0"),
    "peepbank": ("peepbank.json", "0.1.0"),
    "oxbend": ("oxbend.json", "0.1.0"),
    "dillcroft": ("dillcroft.json", "0.1.0"),
    "coldrow": ("coldrow.json", "0.1.0"),
    "docketrow": ("docketrow.json", "0.1.0"),
    "oakcircuit": ("oakcircuit.json", "0.1.0"),
    "zipwake": ("zipwake.json", "0.1.0"),
    "pinecourse": ("pinecourse.json", "0.1.0"),
    "ashvault": ("ashvault.json", "0.1.0"),
    "claykin": ("claykin.json", "0.1.0"),
    "pinetray": ("pinetray.json", "0.1.0"),
    "tickspin": ("tickspin.json", "0.1.0"),
    "knotmart": ("knotmart.json", "0.1.0"),
    "loamrest": ("loamrest.json", "0.1.0"),
    "mosscradle": ("mosscradle.json", "0.1.0"),
    "pivotreed": ("pivotreed.json", "0.1.0"),
    "tickmantel": ("tickmantel.json", "0.1.0"),
    "madderweft": ("madderweft.json", "0.1.0"),
    "fringegate": ("fringegate.json", "0.1.0"),
    "slurprow": ("slurprow.json", "0.1.0"),
    "mudrun": ("mudrun.json", "0.1.0"),
    "goldleaf": ("goldleaf.json", "0.1.0"),
    "redladle": ("redladle.json", "0.1.0"),
    "stockrail": ("stockrail.json", "0.1.0"),
    "oysterline": ("oysterline.json", "0.1.0"),
    "ebbcut": ("ebbcut.json", "0.1.0"),
    "shellgold": ("shellgold.json", "0.1.0"),
    "dawnclose": ("dawnclose.json", "0.1.0"),
    "dopgem": ("dopgem.json", "0.1.0"),
    "setclub": ("setclub.json", "0.1.0"),
    "ashhoist": ("ashhoist.json", "0.1.0"),
    "cutglow": ("cutglow.json", "0.1.0"),
    "violetfault": ("violetfault.json", "0.1.0"),
    "limecourt": ("limecourt.json", "0.1.0"),
    "bluebreak": ("bluebreak.json", "0.1.0"),
    "mortarcamp": ("mortarcamp.json", "0.1.0"),
    "ashmend": ("ashmend.json", "0.1.0"),
    "oilmark": ("oilmark.json", "0.1.0"),
    "peatwalk": ("peatwalk.json", "0.1.0"),
    "poolhiss": ("poolhiss.json", "0.1.0"),
    "matstone": ("matstone.json", "0.1.0"),
    "olivefold": ("olivefold.json", "0.1.0"),
    "boghitch": ("boghitch.json", "0.1.0"),
    "logspan": ("logspan.json", "0.1.0"),
    "mistlinen": ("mistlinen.json", "0.1.0"),
    "miststep": ("miststep.json", "0.1.0"),
    "gatecrowd": ("gatecrowd.json", "0.1.0"),
    "chiselcut": ("chiselcut.json", "0.1.0"),
    "hearthvale": ("hearthvale.json", "0.1.0"),
    "loopport": ("loopport.json", "0.1.0"),
    "apronlight": ("apronlight.json", "0.1.0"),
    "griffstone": ("griffstone.json", "0.1.0"),
    "veinrise": ("veinrise.json", "0.1.0"),
    "nookettle": ("nookettle.json", "0.1.0"),
    "rootbank": ("rootbank.json", "0.1.0"),
    "leafroad": ("leafroad.json", "0.1.0"),
    "towild": ("towild.json", "0.1.0"),
    "nutglean": ("nutglean.json", "0.1.0"),
    "burrwood": ("burrwood.json", "0.1.0"),
    "hearthstrap": ("hearthstrap.json", "0.1.0"),
    "shellstead": ("shellstead.json", "0.1.0"),
    "hoprise": ("hoprise.json", "0.1.0"),
    "sproutmalt": ("sproutmalt.json", "0.1.0"),
    "binehill": ("binehill.json", "0.1.0"),
    "prizepin": ("prizepin.json", "0.1.0"),
    "sluicedrop": ("sluicedrop.json", "0.1.0"),
    "tokenloop": ("tokenloop.json", "0.1.0"),
    "pulsehall": ("pulsehall.json", "0.1.0"),
    "latchtail": ("latchtail.json", "0.1.0"),
    "siltvault": ("siltvault.json", "0.1.0"),
    "weircatch": ("weircatch.json", "0.1.0"),
    "nileplume": ("nileplume.json", "0.1.0"),
    "rushwing": ("rushwing.json", "0.1.0"),
    "rimepuff": ("rimepuff.json", "0.1.0"),
    "skymark": ("skymark.json", "0.1.0"),
    "loafkeep": ("loafkeep.json", "0.1.0"),
    "rimewatch": ("rimewatch.json", "0.1.0"),
    "postloft": ("postloft.json", "0.1.0"),
    "sealwind": ("sealwind.json", "0.1.0"),
    "mazeglen": ("mazeglen.json", "0.1.0"),
    "leafcourt": ("leafcourt.json", "0.1.0"),
    "larkmaze": ("larkmaze.json", "0.1.0"),
    "trekcrest": ("trekcrest.json", "0.1.0"),
    "potglen": ("potglen.json", "0.1.0"),
    "cragbleat": ("cragbleat.json", "0.1.0"),
    "droverbell": ("droverbell.json", "0.1.0"),
    "airfold": ("airfold.json", "0.1.0"),
    "ironzig": ("ironzig.json", "0.1.0"),
    "humkey": ("humkey.json", "0.1.0"),
    "pingkin": ("pingkin.json", "0.1.0"),
    "chordsink": ("chordsink.json", "0.1.0"),
    "syruprow": ("syruprow.json", "0.1.0"),
    "limbcrest": ("limbcrest.json", "0.1.0"),
    "honeyturn": ("honeyturn.json", "0.1.0"),
    "caneshade": ("caneshade.json", "0.1.0"),
    "rainfold": ("rainfold.json", "0.1.0"),
    "vinespan": ("vinespan.json", "0.1.0"),
    "woodmark": ("woodmark.json", "0.1.0"),
    "delfbloom": ("delfbloom.json", "0.1.0"),
    "hearthblue": ("hearthblue.json", "0.1.0"),
    "friezegold": ("friezegold.json", "0.1.0"),
    "rowrise": ("rowrise.json", "0.1.0"),
    "reinwake": ("reinwake.json", "0.1.0"),
    "sunbull": ("sunbull.json", "0.1.0"),
    "eavesfolk": ("eavesfolk.json", "0.1.0"),
    "zincroft": ("zincroft.json", "0.1.0"),
    "chimecrew": ("chimecrew.json", "0.1.0"),
    "waxmark": ("waxmark.json", "0.1.0"),
    "chimehall": ("chimehall.json", "0.1.0"),
    "rillkin": ("rillkin.json", "0.1.0"),
    "bellgear": ("bellgear.json", "0.1.0"),
    "wellveil": ("wellveil.json", "0.1.0"),
    "mistpipe": ("mistpipe.json", "0.1.0"),
    "bellrun": ("bellrun.json", "0.1.0"),
    "turncall": ("turncall.json", "0.1.0"),
    "floodstep": ("floodstep.json", "0.1.0"),
    "reedholm": ("reedholm.json", "0.1.0"),
    "stepwater": ("stepwater.json", "0.1.0"),
    "cloudbean": ("cloudbean.json", "0.1.0"),
    "feastboard": ("feastboard.json", "0.1.0"),
    "brothbarrel": ("brothbarrel.json", "0.1.0"),
    "mossheel": ("mossheel.json", "0.1.0"),
    "ivorycamp": ("ivorycamp.json", "0.1.0"),
    "russetwall": ("russetwall.json", "0.1.0"),
    "sunpane": ("sunpane.json", "0.1.0"),
    "goldrind": ("goldrind.json", "0.1.0"),
    "hearthpine": ("hearthpine.json", "0.1.0"),
    "wavewyrm": ("wavewyrm.json", "0.1.0"),
    "rushbell": ("rushbell.json", "0.1.0"),
    "deepbore": ("deepbore.json", "0.1.0"),
    "looprail": ("looprail.json", "0.1.0"),
    "needleway": ("needleway.json", "0.1.0"),
    "emberwood": ("emberwood.json", "0.1.0"),
    "tickwatch": ("tickwatch.json", "0.1.0"),
    "hourspire": ("hourspire.json", "0.1.0"),
    "floeherd": ("floeherd.json", "0.1.0"),
    "tundramat": ("tundramat.json", "0.1.0"),
    "sunward": ("sunward.json", "0.1.0"),
    "ribbonbay": ("ribbonbay.json", "0.1.0"),
    "brinebreak": ("brinebreak.json", "0.1.0"),
    "keelpit": ("keelpit.json", "0.1.0"),
    "ribshore": ("ribshore.json", "0.1.0"),
    "cherryplate": ("cherryplate.json", "0.1.0"),
    "jetmalt": ("jetmalt.json", "0.1.0"),
    "vaultsilk": ("vaultsilk.json", "0.1.0"),
    "giltstripe": ("giltstripe.json", "0.1.0"),
    "cacheglow": ("cacheglow.json", "0.1.0"),
    "reedspire": ("reedspire.json", "0.1.0"),
    "cinnapool": ("cinnapool.json", "0.1.0"),
    "ditchward": ("ditchward.json", "0.1.0"),
    "latchspan": ("latchspan.json", "0.1.0"),
    "rotturn": ("rotturn.json", "0.1.0"),
    "shareleaf": ("shareleaf.json", "0.1.0"),
    "flarelock": ("flarelock.json", "0.1.0"),
    "dayvault": ("dayvault.json", "0.1.0"),
    "glintbug": ("glintbug.json", "0.1.0"),
    "branchpin": ("branchpin.json", "0.1.0"),
    "thistleline": ("thistleline.json", "0.1.0"),
    "rillmark": ("rillmark.json", "0.1.0"),
    "alderchew": ("alderchew.json", "0.1.0"),
    "waxwelt": ("waxwelt.json", "0.1.0"),
    "quillcap": ("quillcap.json", "0.1.0"),
    "pealcast": ("pealcast.json", "0.1.0"),
    "rainmaw": ("rainmaw.json", "0.1.0"),
    "gearfield": ("gearfield.json", "0.1.0"),
    "groovefold": ("groovefold.json", "0.1.0"),
    "velvetake": ("velvetake.json", "0.1.0"),
    "opalrime": ("opalrime.json", "0.1.0"),
    "emberbirch": ("emberbirch.json", "0.1.0"),
    "shellfair": ("shellfair.json", "0.1.0"),
    "reednest": ("reednest.json", "0.1.0"),
    "cutgalley": ("cutgalley.json", "0.1.0"),
    "rushcabin": ("rushcabin.json", "0.1.0"),
    "duskflare": ("duskflare.json", "0.1.0"),
    "eaveskeep": ("eaveskeep.json", "0.1.0"),
    "beamcroft": ("beamcroft.json", "0.1.0"),
    "puffwhirl": ("puffwhirl.json", "0.1.0"),
    "hushfruit": ("hushfruit.json", "0.1.0"),
    "eelward": ("eelward.json", "0.1.0"),
    "underflow": ("underflow.json", "0.1.0"),
    "dayward": ("dayward.json", "0.1.0"),
    "bluewing": ("bluewing.json", "0.1.0"),
    "kerbline": ("kerbline.json", "0.1.0"),
    "stringbright": ("stringbright.json", "0.1.0"),
    "toybriar": ("toybriar.json", "0.1.0"),
    "highswath": ("highswath.json", "0.1.0"),
    "cragkid": ("cragkid.json", "0.1.0"),
    "keywatch": ("keywatch.json", "0.1.0"),
    "sealbench": ("sealbench.json", "0.1.0"),
    "freshwalk": ("freshwalk.json", "0.1.0"),
    "batchbay": ("batchbay.json", "0.1.0"),
    "grasscall": ("grasscall.json", "0.1.0"),
    "ochrepool": ("ochrepool.json", "0.1.0"),
    "sunbark": ("sunbark.json", "0.1.0"),
    "roseling": ("roseling.json", "0.1.0"),
    "brinehollow": ("brinehollow.json", "0.1.0"),
    "bellmoor": ("bellmoor.json", "0.1.0"),
    "cloudmedusa": ("cloudmedusa.json", "0.1.0"),
    "teaweald": ("teaweald.json", "0.1.0"),
    "leafstep": ("leafstep.json", "0.1.0"),
    "charterward": ("charterward.json", "0.1.0"),
    "gemwright": ("gemwright.json", "0.1.0"),
    "verdantcourt": ("verdantcourt.json", "0.1.0"),
    "amberveil": ("amberveil.json", "0.1.0"),
    "siroccourt": ("siroccourt.json", "0.1.0"),
    "mistfern": ("mistfern.json", "0.1.0"),
    "bladeclub": ("bladeclub.json", "0.1.0"),
    "plumepaint": ("plumepaint.json", "0.1.0"),
    "moontroupe": ("moontroupe.json", "0.1.0"),
    "rootspell": ("rootspell.json", "0.1.0"),
    "updrift": ("updrift.json", "0.1.0"),
    "snowcarrier": ("snowcarrier.json", "0.1.0"),
    "heatworn": ("heatworn.json", "0.1.0"),
    "cinderthroat": ("cinderthroat.json", "0.1.0"),
    "canterpost": ("canterpost.json", "0.1.0"),
    "reinwright": ("reinwright.json", "0.1.0"),
    "braidvale": ("braidvale.json", "0.1.0"),
    "cloudculm": ("cloudculm.json", "0.1.0"),
    "harborfive": ("harborfive.json", "0.1.0"),
    "propbank": ("propbank.json", "0.1.0"),
    "brackroot": ("brackroot.json", "0.1.0"),
    "stillpetal": ("stillpetal.json", "0.1.0"),
    "violetacre": ("violetacre.json", "0.1.0"),
    "stratacamp": ("stratacamp.json", "0.1.0"),
    "relicshale": ("relicshale.json", "0.1.0"),
    "wickglass": ("wickglass.json", "0.1.0"),
    "gullflare": ("gullflare.json", "0.1.0"),
    "mintpool": ("mintpool.json", "0.1.0"),
    "doorbell": ("doorbell.json", "0.1.0"),
    "brickmarch": ("brickmarch.json", "0.1.0"),
    "cantorwell": ("cantorwell.json", "0.1.0"),
    "ogeefall": ("ogeefall.json", "0.1.0"),
    "crowdfold": ("crowdfold.json", "0.1.0"),
    "pulsepark": ("pulsepark.json", "0.1.0"),
    "shellbarter": ("shellbarter.json", "0.1.0"),
    "reefspire": ("reefspire.json", "0.1.0"),
    "glimclick": ("glimclick.json", "0.1.0"),
    "bunlane": ("bunlane.json", "0.1.0"),
    "wrenbrake": ("wrenbrake.json", "0.1.0"),
    "embermint": ("embermint.json", "0.1.0"),
    "mintwell": ("mintwell.json", "0.1.0"),
    "pawlkeep": ("pawlkeep.json", "0.1.0"),
    "rayvault": ("rayvault.json", "0.1.0"),
    "cocoonhill": ("cocoonhill.json", "0.1.0"),
    "paddygold": ("paddygold.json", "0.1.0"),
    "mothsigil": ("mothsigil.json", "0.1.0"),
    "liftline": ("liftline.json", "0.1.0"),
    "roofsprig": ("roofsprig.json", "0.1.0"),
    "chainford": ("chainford.json", "0.1.0"),
    "tidemark": ("tidemark.json", "0.1.0"),
    "sporevale": ("sporevale.json", "0.1.0"),
    "gillsong": ("gillsong.json", "0.1.0"),
    "crewfleet": ("crewfleet.json", "0.1.0"),
    "vaultstep": ("vaultstep.json", "0.1.0"),
    "gripstone": ("gripstone.json", "0.1.0"),
    "dustbloom": ("dustbloom.json", "0.1.0"),
    "ochregap": ("ochregap.json", "0.1.0"),
    "hidefair": ("hidefair.json", "0.1.0"),
    "solewick": ("solewick.json", "0.1.0"),
    "riftspill": ("riftspill.json", "0.1.0"),
    "quillrun": ("quillrun.json", "0.1.0"),
    "dovespire": ("dovespire.json", "0.1.0"),
    "mossremedy": ("mossremedy.json", "0.1.0"),
    "bastwood": ("bastwood.json", "0.1.0"),
    "flaxfen": ("flaxfen.json", "0.1.0"),
    "pinlane": ("pinlane.json", "0.1.0"),
    "pressbay": ("pressbay.json", "0.1.0"),
    "prismhush": ("prismhush.json", "0.1.0"),
    "deepfare": ("deepfare.json", "0.1.0"),
    "pasturetide": ("pasturetide.json", "0.1.0"),
    "sapstitch": ("sapstitch.json", "0.1.0"),
    "boughshell": ("boughshell.json", "0.1.0"),
    "salttrace": ("salttrace.json", "0.1.0"),
    "brinefold": ("brinefold.json", "0.1.0"),
    "verdelark": ("verdelark.json", "0.1.0"),
    "crownrow": ("crownrow.json", "0.1.0"),
    "tiltvale": ("tiltvale.json", "0.1.0"),
    "vigilwax": ("vigilwax.json", "0.1.0"),
    "marrowarch": ("marrowarch.json", "0.1.0"),
    "larkden": ("larkden.json", "0.1.0"),
    "larkflat": ("larkflat.json", "0.1.0"),
    "innbet": ("innbet.json", "0.1.0"),
    "framegate": ("framegate.json", "0.1.0"),
    "staraisle": ("staraisle.json", "0.1.0"),
    "charterbay": ("charterbay.json", "0.1.0"),
    "pikehall": ("pikehall.json", "0.1.0"),
    "vinecross": ("vinecross.json", "0.1.0"),
    "bromelvale": ("bromelvale.json", "0.1.0"),
    "fleecebay": ("fleecebay.json", "0.1.0"),
    "gritfold": ("gritfold.json", "0.1.0"),
    "railholt": ("railholt.json", "0.1.0"),
    "voltpetal": ("voltpetal.json", "0.1.0"),
    "thunderward": ("thunderward.json", "0.1.0"),
    "runstone": ("runstone.json", "0.1.0"),
    "roadwright": ("roadwright.json", "0.1.0"),
    "nacregill": ("nacregill.json", "0.1.0"),
    "blindwater": ("blindwater.json", "0.1.0"),
    "lanehouse": ("lanehouse.json", "0.1.0"),
    "splitwake": ("splitwake.json", "0.1.0"),
    "towbank": ("towbank.json", "0.1.0"),
    "quaybeat": ("quaybeat.json", "0.1.0"),
    "boltloft": ("boltloft.json", "0.1.0"),
    "tarhaven": ("tarhaven.json", "0.1.0"),
    "fishyard": ("fishyard.json", "0.1.0"),
    "ochrestep": ("ochrestep.json", "0.1.0"),
    "feltstream": ("feltstream.json", "0.1.0"),
    "alpenguard": ("alpenguard.json", "0.1.0"),
    "rushbraid": ("rushbraid.json", "0.1.0"),
    "reedquay": ("reedquay.json", "0.1.0"),
    "rootwick": ("rootwick.json", "0.1.0"),
    "sporevault": ("sporevault.json", "0.1.0"),
    "skerryfolk": ("skerryfolk.json", "0.1.0"),
    "spindrift": ("spindrift.json", "0.1.0"),
    "solpatio": ("solpatio.json", "0.1.0"),
    "nouvelle": ("nouvelle.json", "0.1.0"),
    "storecell": ("storecell.json", "0.1.0"),
    "driftward": ("driftward.json", "0.1.0"),
    "rimeswitch": ("rimeswitch.json", "0.1.0"),
    "twistfen": ("twistfen.json", "0.1.0"),
    "hartmere": ("hartmere.json", "0.1.0"),
    "scaldbeck": ("scaldbeck.json", "0.1.0"),
    "cloverpail": ("cloverpail.json", "0.1.0"),
    "bowhollow": ("bowhollow.json", "0.1.0"),
    "chordstead": ("chordstead.json", "0.1.0"),
    "miredawn": ("miredawn.json", "0.1.0"),
    "warpcrest": ("warpcrest.json", "0.1.0"),
    "brinecot": ("brinecot.json", "0.1.0"),
    "rosechapel": ("rosechapel.json", "0.1.0"),
    "vesperbay": ("vesperbay.json", "0.1.0"),
    "loanbridge": ("loanbridge.json", "0.1.0"),
    "stackmere": ("stackmere.json", "0.1.0"),
    "underhaul": ("underhaul.json", "0.1.0"),
    "veinspan": ("veinspan.json", "0.1.0"),
    "cogwrit": ("cogwrit.json", "0.1.0"),
    "fieldbeat": ("fieldbeat.json", "0.1.0"),
    "bellowsrest": ("bellowsrest.json", "0.1.0"),
    "hopgarth": ("hopgarth.json", "0.1.0"),
    "pearwain": ("pearwain.json", "0.1.0"),
    "scoredeck": ("scoredeck.json", "0.1.0"),
    "railbend": ("railbend.json", "0.1.0"),
    "cragroute": ("cragroute.json", "0.1.0"),
    "leafscurry": ("leafscurry.json", "0.1.0"),
    "leafpress": ("leafpress.json", "0.1.0"),
    "ochrecoil": ("ochrecoil.json", "0.1.0"),
    "petalcourt": ("petalcourt.json", "0.1.0"),
    "blossomford": ("blossomford.json", "0.1.0"),
    "plumbdeep": ("plumbdeep.json", "0.1.0"),
    "batspire": ("batspire.json", "0.1.0"),
    "rivetkit": ("rivetkit.json", "0.1.0"),
    "silkfold": ("silkfold.json", "0.1.0"),
    "lockbend": ("lockbend.json", "0.1.0"),
    "tidebrim": ("tidebrim.json", "0.1.0"),
    "kettleacre": ("kettleacre.json", "0.1.0"),
    "pinehalter": ("pinehalter.json", "0.1.0"),
    "snowiron": ("snowiron.json", "0.1.0"),
    "packridge": ("packridge.json", "0.1.0"),
    "spanrock": ("spanrock.json", "0.1.0"),
    "dunepalm": ("dunepalm.json", "0.1.0"),
    "grovebag": ("grovebag.json", "0.1.0"),
    "knotshore": ("knotshore.json", "0.1.0"),
    "tallowquay": ("tallowquay.json", "0.1.0"),
    "ridgepost": ("ridgepost.json", "0.1.0"),
    "routebell": ("routebell.json", "0.1.0"),
    "limebar": ("limebar.json", "0.1.0"),
    "woadvale": ("woadvale.json", "0.1.0"),
    "flintwatch": ("flintwatch.json", "0.1.0"),
    "turnwell": ("turnwell.json", "0.1.0"),
    "nacreway": ("nacreway.json", "0.1.0"),
    "moontide": ("moontide.json", "0.1.0"),
    "hyssopgate": ("hyssopgate.json", "0.1.0"),
    "crustwick": ("crustwick.json", "0.1.0"),
    "vespervine": ("vespervine.json", "0.1.0"),
    "briarbank": ("briarbank.json", "0.1.0"),
    "violetcut": ("violetcut.json", "0.1.0"),
    "hushvault": ("hushvault.json", "0.1.0"),
    "oatsway": ("oatsway.json", "0.1.0"),
    "rushmere": ("rushmere.json", "0.1.0"),
    "bronzechime": ("bronzechime.json", "0.1.0"),
    "latchwell": ("latchwell.json", "0.1.0"),
    "driftlane": ("driftlane.json", "0.1.0"),
    "sleetstar": ("sleetstar.json", "0.1.0"),
    "parkbend": ("parkbend.json", "0.1.0"),
    "presswalk": ("presswalk.json", "0.1.0"),
    "curbcraft": ("curbcraft.json", "0.1.0"),
    "branchwake": ("branchwake.json", "0.1.0"),
    "foamline": ("foamline.json", "0.1.0"),
    "coalrest": ("coalrest.json", "0.1.0"),
    "pomerill": ("pomerill.json", "0.1.0"),
    "teabrim": ("teabrim.json", "0.1.0"),
    "canalwick": ("canalwick.json", "0.1.0"),
    "giltleaf": ("giltleaf.json", "0.1.0"),
    "tiderise": ("tiderise.json", "0.1.0"),
    "woolgate": ("woolgate.json", "0.1.0"),
    "oarholt": ("oarholt.json", "0.1.0"),
    "goldskein": ("goldskein.json", "0.1.0"),
    "stagfold": ("stagfold.json", "0.1.0"),
    "voltrow": ("voltrow.json", "0.1.0"),
    "winterhaul": ("winterhaul.json", "0.1.0"),
    "pawamble": ("pawamble.json", "0.1.0"),
    "duskcap": ("duskcap.json", "0.1.0"),
    "hearthstride": ("hearthstride.json", "0.1.0"),
    "ashlaunder": ("ashlaunder.json", "0.1.0"),
    "rushford": ("rushford.json", "0.1.0"),
    "crusthaven": ("crusthaven.json", "0.1.0"),
    "swimwick": ("swimwick.json", "0.1.0"),
    "vellumstar": ("vellumstar.json", "0.1.0"),
    "cairnwatch": ("cairnwatch.json", "0.1.0"),
    "pipledge": ("pipledge.json", "0.1.0"),
    "pennquay": ("pennquay.json", "0.1.0"),
    "finknot": ("finknot.json", "0.1.0"),
    "mintcourt": ("mintcourt.json", "0.1.0"),
    "brinepear": ("brinepear.json", "0.1.0"),
    "slatechain": ("slatechain.json", "0.1.0"),
    "tractionhill": ("tractionhill.json", "0.1.0"),
    "linenwake": ("linenwake.json", "0.1.0"),
    "scoriawake": ("scoriawake.json", "0.1.0"),
    "codexmere": ("codexmere.json", "0.1.0"),
    "curdwell": ("curdwell.json", "0.1.0"),
    "rimeveil": ("rimeveil.json", "0.1.0"),
    "hourspring": ("hourspring.json", "0.1.0"),
    "luxrow": ("luxrow.json", "0.1.0"),
    "chafford": ("chafford.json", "0.1.0"),
    "kitespur": ("kitespur.json", "0.1.0"),
    "cragvow": ("cragvow.json", "0.1.0"),
    "underspill": ("underspill.json", "0.1.0"),
    "hoofwell": ("hoofwell.json", "0.1.0"),
    "sedgehide": ("sedgehide.json", "0.1.0"),
    "barterhall": ("barterhall.json", "0.1.0"),
    "dunewick": ("dunewick.json", "0.1.0"),
    "atollight": ("atollight.json", "0.1.0"),
    "seedfoot": ("seedfoot.json", "0.1.0"),
    "wolfbar": ("wolfbar.json", "0.1.0"),
    "walnutrise": ("walnutrise.json", "0.1.0"),
    "twinegate": ("twinegate.json", "0.1.0"),
    "taluspass": ("taluspass.json", "0.1.0"),
    "civicdesk": ("civicdesk.json", "0.1.0"),
    "roundsett": ("roundsett.json", "0.1.0"),
    "astralock": ("astralock.json", "0.1.0"),
    "spoutlane": ("spoutlane.json", "0.1.0"),
    "rainline": ("rainline.json", "0.1.0"),
    "grottofen": ("grottofen.json", "0.1.0"),
    "cityway": ("cityway.json", "0.1.0"),
    "wispbank": ("wispbank.json", "0.1.0"),
    "violetwell": ("violetwell.json", "0.1.0"),
    "hearthcourt": ("hearthcourt.json", "0.1.0"),
    "dunford": ("dunford.json", "0.1.0"),
    "hedgefield": ("hedgefield.json", "0.1.0"),
    "quireford": ("quireford.json", "0.1.0"),
    "shalewind": ("shalewind.json", "0.1.0"),
    "cragline": ("cragline.json", "0.1.0"),
    "pipwell": ("pipwell.json", "0.1.0"),
    "darkchain": ("darkchain.json", "0.1.0"),
    "hubway": ("hubway.json", "0.1.0"),
    "mycelune": ("mycelune.json", "0.1.0"),
    "fluxhill": ("fluxhill.json", "0.1.0"),
    "brasswick": ("brasswick.json", "0.1.0"),
    "orehaul": ("orehaul.json", "0.1.0"),
    "kitepark": ("kitepark.json", "0.1.0"),
    "butterfold": ("butterfold.json", "0.1.0"),
    "reedmere": ("reedmere.json", "0.1.0"),
    "loomfloor": ("loomfloor.json", "0.1.0"),
    "cragwatch": ("cragwatch.json", "0.1.0"),
    "oakstain": ("oakstain.json", "0.1.0"),
    "velvetpin": ("velvetpin.json", "0.1.0"),
    "irisrun": ("irisrun.json", "0.1.0"),
    "russetrow": ("russetrow.json", "0.1.0"),
    "embercopse": ("embercopse.json", "0.1.0"),
    "vaultwater": ("vaultwater.json", "0.1.0"),
    "brookcast": ("brookcast.json", "0.1.0"),
    "alderpad": ("alderpad.json", "0.1.0"),
    "meridian": ("meridian.json", "0.1.0"),
    "jessvale": ("jessvale.json", "0.1.0"),
    "boughbell": ("boughbell.json", "0.1.0"),
    "veinfall": ("veinfall.json", "0.1.0"),
    "vitrelle": ("vitrelle.json", "0.1.0"),
    "leaflight": ("leaflight.json", "0.1.0"),
    "bellreach": ("bellreach.json", "0.1.0"),
    "spokehill": ("spokehill.json", "0.1.0"),
    "craftfolk": ("craftfolk.json", "0.1.0"),
    "rushfen": ("rushfen.json", "0.1.0"),
    "oatwatch": ("oatwatch.json", "0.1.0"),
    "capcellar": ("capcellar.json", "0.1.0"),
    "seedplot": ("seedplot.json", "0.1.0"),
    "flintbend": ("flintbend.json", "0.1.0"),
    "gloamleaf": ("gloamleaf.json", "0.1.0"),
    "spinrow": ("spinrow.json", "0.1.0"),
    "crustmere": ("crustmere.json", "0.1.0"),
    "shellbay": ("shellbay.json", "0.1.0"),
    "lowstrand": ("lowstrand.json", "0.1.0"),
    "cairnview": ("cairnview.json", "0.1.0"),
    "combwell": ("combwell.json", "0.1.0"),
    "brinebell": ("brinebell.json", "0.1.0"),
    "mossveil": ("mossveil.json", "0.1.0"),
    "orbitglass": ("orbitglass.json", "0.1.0"),
    "saffronway": ("saffronway.json", "0.1.0"),
    "foamcourt": ("foamcourt.json", "0.1.0"),
    "posthorn": ("posthorn.json", "0.1.0"),
    "crownscar": ("crownscar.json", "0.1.0"),
    "ridgefold": ("ridgefold.json", "0.1.0"),
    "chalkwick": ("chalkwick.json", "0.1.0"),
    "pinekerf": ("pinekerf.json", "0.1.0"),
    "driftice": ("driftice.json", "0.1.0"),
    "summergold": ("summergold.json", "0.1.0"),
    "rainford": ("rainford.json", "0.1.0"),
    "pearlfen": ("pearlfen.json", "0.1.0"),
    "glasshouse": ("glasshouse.json", "0.1.0"),
    "fernline": ("fernline.json", "0.1.0"),
    "maltfield": ("maltfield.json", "0.1.0"),
    "coppersnout": ("coppersnout.json", "0.1.0"),
    "winterkeep": ("winterkeep.json", "0.1.0"),
    "slatecut": ("slatecut.json", "0.1.0"),
    "peakrest": ("peakrest.json", "0.1.0"),
    "vesperhall": ("vesperhall.json", "0.1.0"),
    "tideglass": ("tideglass.json", "0.1.0"),
    "stonecourt": ("stonecourt.json", "0.1.0"),
    "skyrail": ("skyrail.json", "0.1.0"),
    "fernwick": ("fernwick.json", "0.1.0"),
    "foxrelay": ("foxrelay.json", "0.1.0"),
    "boughway": ("boughway.json", "0.1.0"),
    "walnut": ("walnut.json", "0.1.0"),
    "drownwell": ("drownwell.json", "0.1.0"),
    "lockmere": ("lockmere.json", "0.1.0"),
    "redwick": ("redwick.json", "0.1.0"),
    "reedbend": ("reedbend.json", "0.1.0"),
    "kestrel": ("kestrel.json", "0.1.0"),
    "skerry": ("skerry.json", "0.1.0"),
    "pennypop": ("pennypop.json", "0.1.0"),
    "greywold": ("greywold.json", "0.1.0"),
    "ironworks": ("ironworks.json", "0.1.0"),
    "fellbeck": ("fellbeck.json", "0.1.0"),
    "nightbloom": ("nightbloom.json", "0.1.0"),
    "brooklinen": ("brooklinen.json", "0.1.0"),
    "rowanstep": ("rowanstep.json", "0.1.0"),
    "runeplate": ("runeplate.json", "0.1.0"),
    "honeystring": ("honeystring.json", "0.1.0"),
    "frosthearth": ("frosthearth.json", "0.1.0"),
    "asterhall": ("asterhall.json", "0.1.0"),
    "westmere": ("westmere.json", "0.1.0"),
    "saffron": ("saffron.json", "0.1.0"),
    "weftwood": ("weftwood.json", "0.1.0"),
    "northline": ("northline.json", "0.1.0"),
    "lanecrest": ("lanecrest.json", "0.1.0"),
    "bitgarden": ("bitgarden.json", "0.1.0"),
    "hillfold": ("hillfold.json", "0.1.0"),
    "castleward": ("castleward.json", "0.1.0"),
    "deepvault": ("deepvault.json", "0.1.0"),
    "ravenfell": ("ravenfell.json", "0.1.0"),
    "emberpost": ("emberpost.json", "0.1.0"),
    "brinehook": ("brinehook.json", "0.1.0"),
    "runwood": ("runwood.json", "0.1.0"),
    "ironvein": ("ironvein.json", "0.1.0"),
    "saltmarsh": ("saltmarsh.json", "0.1.0"),
    "havenflat": ("havenflat.json", "0.1.0"),
    "crustmill": ("crustmill.json", "0.1.0"),
    "solstice": ("solstice.json", "0.1.0"),
    "burrowfolk": ("burrowfolk.json", "0.1.0"),
    "eastbank": ("eastbank.json", "0.1.0"),
    "glimmerdeep": ("glimmerdeep.json", "0.1.0"),
    "cutstone": ("cutstone.json", "0.1.0"),
    "rosebank": ("rosebank.json", "0.1.0"),
    "starvault": ("starvault.json", "0.1.0"),
    "gilden": ("gilden.json", "0.1.0"),
    "guild": ("guild.json", "0.1.0"),
    "bookhaven": ("bookhaven.json", "0.1.0"),
    "pantry": ("pantry.json", "0.1.0"),
    "lockwater": ("lockwater.json", "0.1.0"),
    "frostpass": ("frostpass.json", "0.1.0"),
    "sunvale": ("sunvale.json", "0.1.0"),
    "claywick": ("claywick.json", "0.1.0"),
    "meadowflight": ("meadowflight.json", "0.1.0"),
    "crosswalk": ("crosswalk.json", "0.1.0"),
    "vaultdeep": ("vaultdeep.json", "0.1.0"),
    "millbank": ("millbank.json", "0.1.0"),
    "oldroad": ("oldroad.json", "0.1.0"),
    "greenhollow": ("greenhollow.json", "0.1.0"),
    "timbercross": ("timbercross.json", "0.1.0"),
    "hearthmarks": ("hearthmarks.json", "0.1.0"),
    "oakrest": ("oakrest.json", "0.1.0"),
    "cinderfair": ("assets.json", "0.2.0"),
    "wayside": ("wayside.json", "0.1.0"),
    "wayfinding": ("wayfinding.json", "0.1.0"),
}
ATLAS = "portable/wayfinding/atlas.png"


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(Path(path).read_text(), object_pairs_hook=unique)


def claim(files, path, owner):
    if path in files:
        raise ValueError(f"{path} claimed by {files[path]} and {owner}")
    files[path] = owner


def same(label, expected, actual):
    missing, extra = set(expected)-set(actual), set(actual)-set(expected)
    if missing or extra:
        raise ValueError(f"{label} missing {sorted(missing)}, unexpected {sorted(extra)}")


def audit(base):
    files, previews, tested, assets, collections = {ATLAS: "atlas"}, {}, {}, {}, {}
    png(ATLAS, (128, 32))
    roads = "portable/oldroad/atlas.png"
    png(roads, (256,32))
    claim(files, roads, "oldroad atlas")
    flight = "portable/meadowflight/atlas.png"
    png(flight, (128,128))
    claim(files, flight, "meadowflight atlas")
    alpine = "portable/frostpass/atlas.png"
    png(alpine, (256,32))
    claim(files, alpine, "frostpass atlas")
    tools = "portable/guild/atlas.png"
    png(tools, (512,32))
    claim(files, tools, "guild atlas")
    magic = "portable/starvault/atlas.png"
    png(magic, (512,32))
    claim(files, magic, "starvault atlas")
    folk = "portable/burrowfolk/atlas.png"
    png(folk, (256,32))
    claim(files, folk, "burrowfolk atlas")
    aquatic = "portable/saltmarsh/atlas.png"
    png(aquatic, (512,32))
    claim(files, aquatic, "saltmarsh atlas")
    deepvault = "portable/deepvault/atlas.png"
    png(deepvault, (512,32))
    claim(files, deepvault, "deepvault atlas")
    castleward = "portable/castleward/atlas.png"
    png(castleward, (512,32))
    claim(files, castleward, "castleward atlas")
    bitgarden = "portable/bitgarden/atlas.png"
    png(bitgarden, (512,32))
    claim(files, bitgarden, "bitgarden atlas")
    runeplate = "portable/runeplate/atlas.png"
    png(runeplate, (512,32))
    claim(files, runeplate, "runeplate atlas")
    nightbloom = "portable/nightbloom/atlas.png"
    png(nightbloom, (512,32))
    claim(files, nightbloom, "nightbloom atlas")
    ironworks = "portable/ironworks/atlas.png"
    png(ironworks, (512,32))
    claim(files, ironworks, "ironworks atlas")
    stonecourt = "portable/stonecourt/atlas.png"
    png(stonecourt, (512,32))
    claim(files, stonecourt, "stonecourt atlas")
    tideglass = "portable/tideglass/atlas.png"
    png(tideglass, (512,32))
    claim(files, tideglass, "tideglass atlas")
    winterkeep = "portable/winterkeep/atlas.png"
    png(winterkeep, (512,32))
    claim(files, winterkeep, "winterkeep atlas")
    glasshouse = "portable/glasshouse/atlas.png"
    png(glasshouse, (512,32))
    claim(files, glasshouse, "glasshouse atlas")
    ridgefold = "portable/ridgefold/atlas.png"
    png(ridgefold, (512,32))
    claim(files, ridgefold, "ridgefold atlas")
    posthorn = "portable/posthorn/atlas.png"
    png(posthorn, (512,32))
    claim(files, posthorn, "posthorn atlas")
    orbitglass = "portable/orbitglass/atlas.png"
    png(orbitglass, (512,32))
    claim(files, orbitglass, "orbitglass atlas")
    cairnview = "portable/cairnview/atlas.png"
    png(cairnview, (512,32))
    claim(files, cairnview, "cairnview atlas")
    shellbay = "portable/shellbay/atlas.png"
    png(shellbay, (512,32))
    claim(files, shellbay, "shellbay atlas")
    seedplot = "portable/seedplot/atlas.png"
    png(seedplot, (512,32))
    claim(files, seedplot, "seedplot atlas")
    craftfolk = "portable/craftfolk/atlas.png"
    png(craftfolk, (512,32))
    claim(files, craftfolk, "craftfolk atlas")
    boughbell = "portable/boughbell/atlas.png"
    png(boughbell, (512,32))
    claim(files, boughbell, "boughbell atlas")
    brookcast = "portable/brookcast/atlas.png"
    png(brookcast, (512,32))
    claim(files, brookcast, "brookcast atlas")
    russetrow = "portable/russetrow/atlas.png"
    png(russetrow, (512,32))
    claim(files, russetrow, "russetrow atlas")
    loomfloor = "portable/loomfloor/atlas.png"
    png(loomfloor, (512,32))
    claim(files, loomfloor, "loomfloor atlas")
    orehaul = "portable/orehaul/atlas.png"
    png(orehaul, (512,32))
    claim(files, orehaul, "orehaul atlas")
    darkchain = "portable/darkchain/atlas.png"
    png(darkchain, (512,32))
    claim(files, darkchain, "darkchain atlas")
    hedgefield = "portable/hedgefield/atlas.png"
    png(hedgefield, (512,32))
    claim(files, hedgefield, "hedgefield atlas")
    cityway = "portable/cityway/atlas.png"
    png(cityway, (512,32))
    claim(files, cityway, "cityway atlas")
    grottofen = "portable/grottofen/atlas.png"
    png(grottofen, (512,32))
    claim(files, grottofen, "grottofen atlas")
    civicdesk = "portable/civicdesk/atlas.png"
    png(civicdesk, (512,32))
    claim(files, civicdesk, "civicdesk atlas")
    taluspass = "portable/taluspass/atlas.png"
    png(taluspass, (512,32))
    claim(files, taluspass, "taluspass atlas")
    atollight = "portable/atollight/atlas.png"
    png(atollight, (512,32))
    claim(files, atollight, "atollight atlas")
    dunewick = "portable/dunewick/atlas.png"
    png(dunewick, (512,32))
    claim(files, dunewick, "dunewick atlas")
    hourspring = "portable/hourspring/atlas.png"
    png(hourspring, (512,32))
    claim(files, hourspring, "hourspring atlas")
    rimeveil = "portable/rimeveil/atlas.png"
    png(rimeveil, (512,32))
    claim(files, rimeveil, "rimeveil atlas")
    finknot = "portable/finknot/atlas.png"
    png(finknot, (512,32))
    claim(files, finknot, "finknot atlas")
    pennquay = "portable/pennquay/atlas.png"
    png(pennquay, (512,32))
    claim(files, pennquay, "pennquay atlas")
    duskcap = "portable/duskcap/atlas.png"
    png(duskcap, (512,32))
    claim(files, duskcap, "duskcap atlas")
    pawamble = "portable/pawamble/atlas.png"
    png(pawamble, (512,32))
    claim(files, pawamble, "pawamble atlas")
    canalwick = "portable/canalwick/atlas.png"
    png(canalwick, (512,32))
    claim(files, canalwick, "canalwick atlas")
    teabrim = "portable/teabrim/atlas.png"
    png(teabrim, (512,32))
    claim(files, teabrim, "teabrim atlas")
    driftlane = "portable/driftlane/atlas.png"
    png(driftlane, (512,32))
    claim(files, driftlane, "driftlane atlas")
    latchwell = "portable/latchwell/atlas.png"
    png(latchwell, (512,32))
    claim(files, latchwell, "latchwell atlas")
    moontide = "portable/moontide/atlas.png"
    png(moontide, (512,32))
    claim(files, moontide, "moontide atlas")
    nacreway = "portable/nacreway/atlas.png"
    png(nacreway, (512,32))
    claim(files, nacreway, "nacreway atlas")
    ridgepost = "portable/ridgepost/atlas.png"
    png(ridgepost, (512,32))
    claim(files, ridgepost, "ridgepost atlas")
    grovebag = "portable/grovebag/atlas.png"
    png(grovebag, (512,32))
    claim(files, grovebag, "grovebag atlas")
    tidebrim = "portable/tidebrim/atlas.png"
    png(tidebrim, (512,32))
    claim(files, tidebrim, "tidebrim atlas")
    rivetkit = "portable/rivetkit/atlas.png"
    png(rivetkit, (512,32))
    claim(files, rivetkit, "rivetkit atlas")
    leafscurry = "portable/leafscurry/atlas.png"
    png(leafscurry, (512,32))
    claim(files, leafscurry, "leafscurry atlas")
    cragroute = "portable/cragroute/atlas.png"
    png(cragroute, (512,32))
    claim(files, cragroute, "cragroute atlas")
    fieldbeat = "portable/fieldbeat/atlas.png"
    png(fieldbeat, (512,32))
    claim(files, fieldbeat, "fieldbeat atlas")
    cogwrit = "portable/cogwrit/atlas.png"
    png(cogwrit, (512,32))
    claim(files, cogwrit, "cogwrit atlas")
    miredawn = "portable/miredawn/atlas.png"
    png(miredawn, (512,32))
    claim(files, miredawn, "miredawn atlas")
    storecell = "portable/storecell/atlas.png"
    png(storecell, (512,32))
    claim(files, storecell, "storecell atlas")
    alpenguard = "portable/alpenguard/atlas.png"
    png(alpenguard, (512,32))
    claim(files, alpenguard, "alpenguard atlas")
    fishyard = "portable/fishyard/atlas.png"
    png(fishyard, (512,32))
    claim(files, fishyard, "fishyard atlas")
    quaybeat = "portable/quaybeat/atlas.png"
    png(quaybeat, (512,32))
    claim(files, quaybeat, "quaybeat atlas")
    towbank = "portable/towbank/atlas.png"
    png(towbank, (512,32))
    claim(files, towbank, "towbank atlas")
    railholt = "portable/railholt/atlas.png"
    png(railholt, (512,32))
    claim(files, railholt, "railholt atlas")
    innbet = "portable/innbet/atlas.png"
    png(innbet, (512,32))
    claim(files, innbet, "innbet atlas")
    verdelark = "portable/verdelark/atlas.png"
    png(verdelark, (512,32))
    claim(files, verdelark, "verdelark atlas")
    pasturetide = "portable/pasturetide/atlas.png"
    png(pasturetide, (512,32))
    claim(files, pasturetide, "pasturetide atlas")
    mossremedy = "portable/mossremedy/atlas.png"
    png(mossremedy, (512,32))
    claim(files, mossremedy, "mossremedy atlas")
    riftspill = "portable/riftspill/atlas.png"
    png(riftspill, (512,32))
    claim(files, riftspill, "riftspill atlas")
    crewfleet = "portable/crewfleet/atlas.png"
    png(crewfleet, (512,32))
    claim(files, crewfleet, "crewfleet atlas")
    mothsigil = "portable/mothsigil/atlas.png"
    png(mothsigil, (512,32))
    claim(files, mothsigil, "mothsigil atlas")
    glimclick = "portable/glimclick/atlas.png"
    png(glimclick, (512,32))
    claim(files, glimclick, "glimclick atlas")
    mintpool = "portable/mintpool/atlas.png"
    png(mintpool, (512,32))
    claim(files, mintpool, "mintpool atlas")
    harborfive = "portable/harborfive/atlas.png"
    png(harborfive, (512,32))
    claim(files, harborfive, "harborfive atlas")
    rootspell = "portable/rootspell/atlas.png"
    png(rootspell, (512,32))
    claim(files, rootspell, "rootspell atlas")
    charterward = "portable/charterward/atlas.png"
    png(charterward, (512,32))
    claim(files, charterward, "charterward atlas")
    grasscall = "portable/grasscall/atlas.png"
    png(grasscall, (512,32))
    claim(files, grasscall, "grasscall atlas")
    kerbline = "portable/kerbline/atlas.png"
    png(kerbline, (512,32))
    claim(files, kerbline, "kerbline atlas")
    duskflare = "portable/duskflare/atlas.png"
    png(duskflare, (512,32))
    claim(files, duskflare, "duskflare atlas")
    gearfield = "portable/gearfield/atlas.png"
    png(gearfield, (512,32))
    claim(files, gearfield, "gearfield atlas")
    glintbug = "portable/glintbug/atlas.png"
    png(glintbug, (512,32))
    claim(files, glintbug, "glintbug atlas")
    cacheglow = "portable/cacheglow/atlas.png"
    png(cacheglow, (512,32))
    claim(files, cacheglow, "cacheglow atlas")
    sunward = "portable/sunward/atlas.png"
    png(sunward, (512,32))
    claim(files, sunward, "sunward atlas")
    rushbell = "portable/rushbell/atlas.png"
    png(rushbell, (512,32))
    claim(files, rushbell, "rushbell atlas")
    feastboard = "portable/feastboard/atlas.png"
    png(feastboard, (512,32))
    claim(files, feastboard, "feastboard atlas")
    cloudbean = "portable/cloudbean/atlas.png"
    png(cloudbean, (512,32))
    claim(files, cloudbean, "cloudbean atlas")
    floodstep = "portable/floodstep/atlas.png"
    png(floodstep, (512,32))
    claim(files, floodstep, "floodstep atlas")
    bellgear = "portable/bellgear/atlas.png"
    png(bellgear, (512,32))
    claim(files, bellgear, "bellgear atlas")
    rillkin = "portable/rillkin/atlas.png"
    png(rillkin, (512,32))
    claim(files, rillkin, "rillkin atlas")
    chimecrew = "portable/chimecrew/atlas.png"
    png(chimecrew, (512,32))
    claim(files, chimecrew, "chimecrew atlas")
    rowrise = "portable/rowrise/atlas.png"
    png(rowrise, (512,32))
    claim(files, rowrise, "rowrise atlas")
    friezegold = "portable/friezegold/atlas.png"
    png(friezegold, (512,32))
    claim(files, friezegold, "friezegold atlas")
    woodmark = "portable/woodmark/atlas.png"
    png(woodmark, (512,32))
    claim(files, woodmark, "woodmark atlas")
    limbcrest = "portable/limbcrest/atlas.png"
    png(limbcrest, (512,32))
    claim(files, limbcrest, "limbcrest atlas")
    syruprow = "portable/syruprow/atlas.png"
    png(syruprow, (512,32))
    claim(files, syruprow, "syruprow atlas")
    humkey = "portable/humkey/atlas.png"
    png(humkey, (512,32))
    claim(files, humkey, "humkey atlas")
    potglen = "portable/potglen/atlas.png"
    png(potglen, (512,32))
    claim(files, potglen, "potglen atlas")
    trekcrest = "portable/trekcrest/atlas.png"
    png(trekcrest, (512,32))
    claim(files, trekcrest, "trekcrest atlas")
    mazeglen = "portable/mazeglen/atlas.png"
    png(mazeglen, (512,32))
    claim(files, mazeglen, "mazeglen atlas")
    skymark = "portable/skymark/atlas.png"
    png(skymark, (512,32))
    claim(files, skymark, "skymark atlas")
    rimepuff = "portable/rimepuff/atlas.png"
    png(rimepuff, (512,32))
    claim(files, rimepuff, "rimepuff atlas")
    weircatch = "portable/weircatch/atlas.png"
    png(weircatch, (512,32))
    claim(files, weircatch, "weircatch atlas")
    sluicedrop = "portable/sluicedrop/atlas.png"
    png(sluicedrop, (512,32))
    claim(files, sluicedrop, "sluicedrop atlas")
    prizepin = "portable/prizepin/atlas.png"
    png(prizepin, (512,32))
    claim(files, prizepin, "prizepin atlas")
    hoprise = "portable/hoprise/atlas.png"
    png(hoprise, (512,32))
    claim(files, hoprise, "hoprise atlas")
    towild = "portable/towild/atlas.png"
    png(towild, (512,32))
    claim(files, towild, "towild atlas")
    leafroad = "portable/leafroad/atlas.png"
    png(leafroad, (512,32))
    claim(files, leafroad, "leafroad atlas")
    hearthvale = "portable/hearthvale/atlas.png"
    png(hearthvale, (512,32))
    claim(files, hearthvale, "hearthvale atlas")
    chiselcut = "portable/chiselcut/atlas.png"
    png(chiselcut, (512,32))
    claim(files, chiselcut, "chiselcut atlas")
    gatecrowd = "portable/gatecrowd/atlas.png"
    png(gatecrowd, (512,32))
    claim(files, gatecrowd, "gatecrowd atlas")
    poolhiss = "portable/poolhiss/atlas.png"
    png(poolhiss, (512,32))
    claim(files, poolhiss, "poolhiss atlas")
    peatwalk = "portable/peatwalk/atlas.png"
    png(peatwalk, (512,32))
    claim(files, peatwalk, "peatwalk atlas")
    oilmark = "portable/oilmark/atlas.png"
    png(oilmark, (512,32))
    claim(files, oilmark, "oilmark atlas")
    ashhoist = "portable/ashhoist/atlas.png"
    png(ashhoist, (512,32))
    claim(files, ashhoist, "ashhoist atlas")
    setclub = "portable/setclub/atlas.png"
    png(setclub, (512,32))
    claim(files, setclub, "setclub atlas")
    dopgem = "portable/dopgem/atlas.png"
    png(dopgem, (512,32))
    claim(files, dopgem, "dopgem atlas")
    goldleaf = "portable/goldleaf/atlas.png"
    png(goldleaf, (512,32))
    claim(files, goldleaf, "goldleaf atlas")
    mudrun = "portable/mudrun/atlas.png"
    png(mudrun, (512,32))
    claim(files, mudrun, "mudrun atlas")
    slurprow = "portable/slurprow/atlas.png"
    png(slurprow, (512,32))
    claim(files, slurprow, "slurprow atlas")
    knotmart = "portable/knotmart/atlas.png"
    png(knotmart, (512,32))
    claim(files, knotmart, "knotmart atlas")
    tickspin = "portable/tickspin/atlas.png"
    png(tickspin, (512,32))
    claim(files, tickspin, "tickspin atlas")
    pinetray = "portable/pinetray/atlas.png"
    png(pinetray, (512,32))
    claim(files, pinetray, "pinetray atlas")
    emberling = "portable/emberling/atlas.png"
    png(emberling, (512,32))
    claim(files, emberling, "emberling atlas")
    cordpine = "portable/cordpine/atlas.png"
    png(cordpine, (512,32))
    claim(files, cordpine, "cordpine atlas")
    writdesk = "portable/writdesk/atlas.png"
    png(writdesk, (512,32))
    claim(files, writdesk, "writdesk atlas")
    frostjar = "portable/frostjar/atlas.png"
    png(frostjar, (512,32))
    claim(files, frostjar, "frostjar atlas")
    willripple = "portable/willripple/atlas.png"
    png(willripple, (512,32))
    claim(files, willripple, "willripple atlas")
    driftbit = "portable/driftbit/atlas.png"
    png(driftbit, (512,32))
    claim(files, driftbit, "driftbit atlas")
    marchtent = "portable/marchtent/atlas.png"
    png(marchtent, (512,32))
    claim(files, marchtent, "marchtent atlas")
    duskvein = "portable/duskvein/atlas.png"
    png(duskvein, (512,32))
    claim(files, duskvein, "duskvein atlas")
    silkstitch = "portable/silkstitch/atlas.png"
    png(silkstitch, (512,32))
    claim(files, silkstitch, "silkstitch atlas")
    pocketlane = "portable/pocketlane/atlas.png"
    png(pocketlane, (512,32))
    claim(files, pocketlane, "pocketlane atlas")
    briarbell = "portable/briarbell/atlas.png"
    png(briarbell, (512,32))
    claim(files, briarbell, "briarbell atlas")
    ridespur = "portable/ridespur/atlas.png"
    png(ridespur, (512,32))
    claim(files, ridespur, "ridespur atlas")
    clayvista = "portable/clayvista/atlas.png"
    png(clayvista, (512,32))
    claim(files, clayvista, "clayvista atlas")
    hearthcap = "portable/hearthcap/atlas.png"
    png(hearthcap, (512,32))
    claim(files, hearthcap, "hearthcap atlas")
    loomvale = "portable/loomvale/atlas.png"
    png(loomvale, (512,32))
    claim(files, loomvale, "loomvale atlas")
    prismveil = "portable/prismveil/atlas.png"
    png(prismveil, (512,32))
    claim(files, prismveil, "prismveil atlas")
    blushbog = "portable/blushbog/atlas.png"
    png(blushbog, (512,32))
    claim(files, blushbog, "blushbog atlas")
    coronetfair = "portable/coronetfair/atlas.png"
    png(coronetfair, (512,32))
    claim(files, coronetfair, "coronetfair atlas")
    nutpost = "portable/nutpost/atlas.png"
    png(nutpost, (512,32))
    claim(files, nutpost, "nutpost atlas")
    twistfloor = "portable/twistfloor/atlas.png"
    png(twistfloor, (512,32))
    claim(files, twistfloor, "twistfloor atlas")
    sparglow = "portable/sparglow/atlas.png"
    png(sparglow, (512,32))
    claim(files, sparglow, "sparglow atlas")
    brinetrace = "portable/brinetrace/atlas.png"
    png(brinetrace, (512,32))
    claim(files, brinetrace, "brinetrace atlas")
    autumngate = "portable/autumngate/atlas.png"
    png(autumngate, (512,32))
    claim(files, autumngate, "autumngate atlas")
    garretglow = "portable/garretglow/atlas.png"
    png(garretglow, (512,32))
    claim(files, garretglow, "garretglow atlas")
    petalflight = "portable/petalflight/atlas.png"
    png(petalflight, (512,32))
    claim(files, petalflight, "petalflight atlas")
    shoretin = "portable/shoretin/atlas.png"
    png(shoretin, (512,32))
    claim(files, shoretin, "shoretin atlas")
    thimbleway = "portable/thimbleway/atlas.png"
    png(thimbleway, (512,32))
    claim(files, thimbleway, "thimbleway atlas")
    kickline = "portable/kickline/atlas.png"
    png(kickline, (512,32))
    claim(files, kickline, "kickline atlas")
    slagrow = "portable/slagrow/atlas.png"
    png(slagrow, (512,32))
    claim(files, slagrow, "slagrow atlas")
    burrgold = "portable/burrgold/atlas.png"
    png(burrgold, (512,32))
    claim(files, burrgold, "burrgold atlas")
    foxwake = "portable/foxwake/atlas.png"
    png(foxwake, (512,32))
    claim(files, foxwake, "foxwake atlas")
    violetbay = "portable/violetbay/atlas.png"
    png(violetbay, (512,32))
    claim(files, violetbay, "violetbay atlas")
    washwheel = "portable/washwheel/atlas.png"
    png(washwheel, (512,32))
    claim(files, washwheel, "washwheel atlas")
    webglen = "portable/webglen/atlas.png"
    png(webglen, (512,32))
    claim(files, webglen, "webglen atlas")
    tariffway = "portable/tariffway/atlas.png"
    png(tariffway, (512,32))
    claim(files, tariffway, "tariffway atlas")
    shellstride = "portable/shellstride/atlas.png"
    png(shellstride, (512,32))
    claim(files, shellstride, "shellstride atlas")
    croproot = "portable/croproot/atlas.png"
    png(croproot, (512,32))
    claim(files, croproot, "croproot atlas")
    squashbell = "portable/squashbell/atlas.png"
    png(squashbell, (512,32))
    claim(files, squashbell, "squashbell atlas")
    fenlit = "portable/fenlit/atlas.png"
    png(fenlit, (512,32))
    claim(files, fenlit, "fenlit atlas")
    tessera = "portable/tessera/atlas.png"
    png(tessera, (512,32))
    claim(files, tessera, "tessera atlas")
    fangroom = "portable/fangroom/atlas.png"
    png(fangroom, (512,32))
    claim(files, fangroom, "fangroom atlas")
    datewell = "portable/datewell/atlas.png"
    png(datewell, (512,32))
    claim(files, datewell, "datewell atlas")
    surfwalk = "portable/surfwalk/atlas.png"
    png(surfwalk, (512,32))
    claim(files, surfwalk, "surfwalk atlas")
    pawpost = "portable/pawpost/atlas.png"
    png(pawpost, (512,32))
    claim(files, pawpost, "pawpost atlas")
    cloverow = "portable/cloverow/atlas.png"
    png(cloverow, (512,32))
    claim(files, cloverow, "cloverow atlas")
    clayhive = "portable/clayhive/atlas.png"
    png(clayhive, (512,32))
    claim(files, clayhive, "clayhive atlas")
    reedgable = "portable/reedgable/atlas.png"
    png(reedgable, (512,32))
    claim(files, reedgable, "reedgable atlas")
    brassguest = "portable/brassguest/atlas.png"
    png(brassguest, (512,32))
    claim(files, brassguest, "brassguest atlas")
    jarvine = "portable/jarvine/atlas.png"
    png(jarvine, (512,32))
    claim(files, jarvine, "jarvine atlas")
    mawfen = "portable/mawfen/atlas.png"
    png(mawfen, (512,32))
    claim(files, mawfen, "mawfen atlas")
    metrojet = "portable/metrojet/atlas.png"
    png(metrojet, (512,32))
    claim(files, metrojet, "metrojet atlas")
    skyplume = "portable/skyplume/atlas.png"
    png(skyplume, (512,32))
    claim(files, skyplume, "skyplume atlas")
    scentstall = "portable/scentstall/atlas.png"
    png(scentstall, (512,32))
    claim(files, scentstall, "scentstall atlas")
    leadvine = "portable/leadvine/atlas.png"
    png(leadvine, (512,32))
    claim(files, leadvine, "leadvine atlas")
    rainpocket = "portable/rainpocket/atlas.png"
    png(rainpocket, (512,32))
    claim(files, rainpocket, "rainpocket atlas")
    crew = "portable/moorwick/crew.png"
    png(crew, (256,96))
    claim(files, crew, "Moorwick crew animation frames")
    moorwick = "portable/moorwick/atlas.png"
    png(moorwick, (512,32))
    claim(files, moorwick, "moorwick atlas")
    for filename,width in (("atlas",512),("steam",256)):
        path = f"portable/maplesyrup/{filename}.png"
        png(path, (width,32))
        claim(files, path, "maple " + filename)
    for filename,width in (("atlas",512),("splash",256)):
        path = f"portable/forgeshift/{filename}.png"
        png(path, (width,32))
        claim(files, path, "forge " + filename)
    for filename,width in (("atlas",512),("strike",256)):
        path = f"portable/pitshift/{filename}.png"
        png(path, (width,32))
        claim(files, path, "quarry " + filename)
    for filename,width in (("atlas",512),("splice",256)):
        path = f"portable/budcare/{filename}.png"
        png(path, (width,32))
        claim(files, path, "orchard " + filename)
    for filename,width in (("atlas",512),("pound",256)):
        path = f"portable/clothyard/{filename}.png"
        png(path, (width,32))
        claim(files, path, "fulling " + filename)
    for filename,width in (("atlas",512),("spin",256)):
        path = f"portable/cryptsigns/{filename}.png"
        png(path, (width,32))
        claim(files, path, "crossrotor " + filename)
    for filename,width in (("atlas",512),("intake",256)):
        path = f"portable/sortables/{filename}.png"
        png(path, (width,32))
        claim(files, path, "dropoff " + filename)
    for filename,width in (("atlas",512),("tide",256)):
        path = f"portable/canalwatch/{filename}.png"
        png(path, (width,32))
        claim(files, path, "canalwatch " + filename)
    for filename,width in (("atlas",512),("salute",256)):
        path = f"portable/nightporter/{filename}.png"
        png(path, (width,32))
        claim(files, path, "nightporter " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/hillwind/{filename}.png"
        png(path, (width,32))
        claim(files, path, "hillwind " + filename)
    for filename,width in (("atlas",512),("flicker",256)):
        path = f"portable/waxlight/{filename}.png"
        png(path, (width,32))
        claim(files, path, "waxlight " + filename)
    for filename,width in (("atlas",512),("sway",256)):
        path = f"portable/hurdles/{filename}.png"
        png(path, (width,32))
        claim(files, path, "hurdles " + filename)
    for filename,width in (("atlas",512),("spill",256)):
        path = f"portable/sunspill/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sunspill " + filename)
    for filename,width in (("atlas",512),):
        path = f"portable/courtflow/{filename}.png"
        png(path, (width,32))
        claim(files, path, "courtflow " + filename)
    for filename,width in (("atlas",512),("dribble",256)):
        path = f"portable/streetshot/{filename}.png"
        png(path, (width,32))
        claim(files, path, "streetshot " + filename)
    for filename,width in (("atlas",512),("raking",256)):
        path = f"portable/podrake/{filename}.png"
        png(path, (width,32))
        claim(files, path, "podrake " + filename)
    for filename,width in (("atlas",512),("shine",256)):
        path = f"portable/runespark/{filename}.png"
        png(path, (width,32))
        claim(files, path, "runespark " + filename)
    for filename,width in (("atlas",512),):
        path = f"portable/cityjoin/{filename}.png"
        png(path, (width,32))
        claim(files, path, "cityjoin " + filename)
    for filename,width in (("atlas",512),("blooming",256)):
        path = f"portable/roseloop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "roseloop " + filename)
    for filename,width in (("atlas",512),("swing",256)):
        path = f"portable/wardglow/{filename}.png"
        png(path, (width,32))
        claim(files, path, "wardglow " + filename)
    for filename,width in (("atlas",512),("wind",256)):
        path = f"portable/liftflag/{filename}.png"
        png(path, (width,32))
        claim(files, path, "liftflag " + filename)
    for filename,width in (("atlas",512),("pulse",256)):
        path = f"portable/icespell/{filename}.png"
        png(path, (width,32))
        claim(files, path, "icespell " + filename)
    for filename,width in (("atlas",512),("night",256)):
        path = f"portable/pitayapick/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pitayapick " + filename)
    for filename,width in (("atlas",512),("unlock",256)):
        path = f"portable/wardkey/{filename}.png"
        png(path, (width,32))
        claim(files, path, "wardkey " + filename)
    for filename,width in (("atlas",512),("winding",256)):
        path = f"portable/tickshop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "tickshop " + filename)
    for filename,width in (("atlas",512),("stride",256)):
        path = f"portable/wagloop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "wagloop " + filename)
    for filename,width in (("atlas",512),("fall",256)):
        path = f"portable/sapsong/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sapsong " + filename)
    for filename,width in (("atlas",512),("turn",256)):
        path = f"portable/roastday/{filename}.png"
        png(path, (width,32))
        claim(files, path, "roastday " + filename)
    for filename,width in (("atlas",512),("stamp",256)):
        path = f"portable/mintmark/{filename}.png"
        png(path, (width,32))
        claim(files, path, "mintmark " + filename)
    for filename,width in (("atlas",512),("flame",256)):
        path = f"portable/flarerise/{filename}.png"
        png(path, (width,32))
        claim(files, path, "flarerise " + filename)
    for filename,width in (("atlas",512),("step",256)):
        path = f"portable/snowmarch/{filename}.png"
        png(path, (width,32))
        claim(files, path, "snowmarch " + filename)
    for filename,width in (("atlas",512),("bubble",256)):
        path = f"portable/jamdrop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "jamdrop " + filename)
    for filename,width in (("atlas",512),("scan",256)):
        path = f"portable/fossilview/{filename}.png"
        png(path, (width,32))
        claim(files, path, "fossilview " + filename)
    for filename,width in (("atlas",512),("level",256)):
        path = f"portable/newsline/{filename}.png"
        png(path, (width,32))
        claim(files, path, "newsline " + filename)
    for filename,width in (("atlas",512),("wind",256)):
        path = f"portable/nutwhirl/{filename}.png"
        png(path, (width,32))
        claim(files, path, "nutwhirl " + filename)
    for filename,width in (("atlas",512),("wobble",256)):
        path = f"portable/shellrock/{filename}.png"
        png(path, (width,32))
        claim(files, path, "shellrock " + filename)
    for filename,width in (("atlas",512),("fill",256)):
        path = f"portable/summerpour/{filename}.png"
        png(path, (width,32))
        claim(files, path, "summerpour " + filename)
    for filename,width in (("atlas",512),("hammer",256)):
        path = f"portable/hooptap/{filename}.png"
        png(path, (width,32))
        claim(files, path, "hooptap " + filename)
    for filename,width in (("atlas",512),("drizzle",256)):
        path = f"portable/dripwax/{filename}.png"
        png(path, (width,32))
        claim(files, path, "dripwax " + filename)
    for filename,width in (("atlas",512),("swing",256)):
        path = f"portable/liftarm/{filename}.png"
        png(path, (width,32))
        claim(files, path, "liftarm " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/redpennant/{filename}.png"
        png(path, (width,32))
        claim(files, path, "redpennant " + filename)
    for filename,width in (("atlas",512),("reveal",256)):
        path = f"portable/hatpop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "hatpop " + filename)
    for filename,width in (("atlas",512),("feeding",256)):
        path = f"portable/peckyard/{filename}.png"
        png(path, (width,32))
        claim(files, path, "peckyard " + filename)
    for filename,width in (("atlas",512),("rolling",256)):
        path = f"portable/kiwirun/{filename}.png"
        png(path, (width,32))
        claim(files, path, "kiwirun " + filename)
    for filename,width in (("atlas",512),("cheers",256)):
        path = f"portable/cupcheer/{filename}.png"
        png(path, (width,32))
        claim(files, path, "cupcheer " + filename)
    for filename,width in (("atlas",512),("pulse",256)):
        path = f"portable/ventpulse/{filename}.png"
        png(path, (width,32))
        claim(files, path, "ventpulse " + filename)
    for filename,width in (("atlas",512),("nibble",256)):
        path = f"portable/pandachew/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pandachew " + filename)
    for filename,width in (("atlas",512),("squeeze",256)):
        path = f"portable/rubyjuice/{filename}.png"
        png(path, (width,32))
        claim(files, path, "rubyjuice " + filename)
    for filename,width in (("atlas",512),("putting",256)):
        path = f"portable/puttshot/{filename}.png"
        png(path, (width,32))
        claim(files, path, "puttshot " + filename)
    for filename,width in (("atlas",512),("wagging",256)):
        path = f"portable/houndwag/{filename}.png"
        png(path, (width,32))
        claim(files, path, "houndwag " + filename)
    for filename,width in (("atlas",512),("hatching",256)):
        path = f"portable/cycadhatch/{filename}.png"
        png(path, (width,32))
        claim(files, path, "cycadhatch " + filename)
    for filename,width in (("atlas",512),("rocking",256)):
        path = f"portable/lagoontide/{filename}.png"
        png(path, (width,32))
        claim(files, path, "lagoontide " + filename)
    for filename,width in (("atlas",512),("beacon",256)):
        path = f"portable/orbitblink/{filename}.png"
        png(path, (width,32))
        claim(files, path, "orbitblink " + filename)
    for filename,width in (("atlas",512),("arrival",256)):
        path = f"portable/liftlight/{filename}.png"
        png(path, (width,32))
        claim(files, path, "liftlight " + filename)
    for filename,width in (("atlas",512),("charging",256)):
        path = f"portable/botcharge/{filename}.png"
        png(path, (width,32))
        claim(files, path, "botcharge " + filename)
    for filename,width in (("atlas",512),("flipping",256)):
        path = f"portable/curbflip/{filename}.png"
        png(path, (width,32))
        claim(files, path, "curbflip " + filename)
    for filename,width in (("atlas",512),("opening",256)):
        path = f"portable/sporepop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sporepop " + filename)
    for filename,width in (("atlas",512),("sweeping",256)):
        path = f"portable/lunascan/{filename}.png"
        png(path, (width,32))
        claim(files, path, "lunascan " + filename)
    for filename,width in (("atlas",512),("blinking",256)):
        path = f"portable/blinkbook/{filename}.png"
        png(path, (width,32))
        claim(files, path, "blinkbook " + filename)
    for filename,width in (("atlas",512),("display",256)):
        path = f"portable/plumefan/{filename}.png"
        png(path, (width,32))
        claim(files, path, "plumefan " + filename)
    for filename,width in (("atlas",512),("pulse",256)):
        path = f"portable/sonarring/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sonarring " + filename)
    for filename,width in (("atlas",512),("twitch",256)):
        path = f"portable/burrowwink/{filename}.png"
        png(path, (width,32))
        claim(files, path, "burrowwink " + filename)
    for filename,width in (("atlas",512),("spin",256)):
        path = f"portable/glintspin/{filename}.png"
        png(path, (width,32))
        claim(files, path, "glintspin " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/listflag/{filename}.png"
        png(path, (width,32))
        claim(files, path, "listflag " + filename)
    for filename,width in (("atlas",512),("bubble",256)):
        path = f"portable/meltpot/{filename}.png"
        png(path, (width,32))
        claim(files, path, "meltpot " + filename)
    for filename,width in (("atlas",512),("gust",256)):
        path = f"portable/fieldwind/{filename}.png"
        png(path, (width,32))
        claim(files, path, "fieldwind " + filename)
    png("portable/voltrail/atlas.png", (512,32))
    claim(files, "portable/voltrail/atlas.png", "voltrail atlas")
    png("portable/berrylane/atlas.png", (512,32))
    claim(files, "portable/berrylane/atlas.png", "berrylane atlas")
    png("portable/snowcut/atlas.png", (512,32))
    claim(files, "portable/snowcut/atlas.png", "snowcut atlas")
    png("portable/deepweir/atlas.png", (512,32))
    claim(files, "portable/deepweir/atlas.png", "deepweir atlas")
    png("portable/skychain/atlas.png", (512,32))
    claim(files, "portable/skychain/atlas.png", "skychain atlas")
    for filename,width in (("atlas",512),("pulse",256)):
        path = f"portable/taxiglow/{filename}.png"
        png(path, (width,32))
        claim(files, path, "taxiglow " + filename)
    for filename,width in (("atlas",512),("bob",256)):
        path = f"portable/otterloot/{filename}.png"
        png(path, (width,32))
        claim(files, path, "otterloot " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/featherpost/{filename}.png"
        png(path, (width,32))
        claim(files, path, "featherpost " + filename)
    png("portable/lumencut/atlas.png", (512,32))
    claim(files, "portable/lumencut/atlas.png", "lumencut atlas")
    png("portable/otterbend/atlas.png", (512,32))
    claim(files, "portable/otterbend/atlas.png", "otterbend atlas")
    png("portable/leafhold/atlas.png", (512,32))
    claim(files, "portable/leafhold/atlas.png", "leafhold atlas")
    for filename,width in (("atlas",512),("glimmer",256)):
        path = f"portable/duskseal/{filename}.png"
        png(path, (width,32))
        claim(files, path, "duskseal " + filename)
    for filename,width in (("atlas",512),("swipe",256)):
        path = f"portable/mallcard/{filename}.png"
        png(path, (width,32))
        claim(files, path, "mallcard " + filename)
    for filename,width in (("atlas",512),("sweep",256)):
        path = f"portable/divepanel/{filename}.png"
        png(path, (width,32))
        claim(files, path, "divepanel " + filename)
    for filename,width in (("atlas",512),("pop",256)):
        path = f"portable/saltstar/{filename}.png"
        png(path, (width,32))
        claim(files, path, "saltstar " + filename)
    for filename,width in (("atlas",512),("spin",256)):
        path = f"portable/softskein/{filename}.png"
        png(path, (width,32))
        claim(files, path, "softskein " + filename)
    for filename,width in (("atlas",512),("simmering",256)):
        path = f"portable/broomjar/{filename}.png"
        png(path, (width,32))
        claim(files, path, "broomjar " + filename)
    for filename,width in (("atlas",512),("stride",256)):
        path = f"portable/moonwork/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "moonwork " + filename)
    for filename,width in (("atlas",512),("swim",256)):
        path = f"portable/finflow/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "finflow " + filename)
    for filename,width in (("atlas",512),("haunt",256)):
        path = f"portable/skyhaunt/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "skyhaunt " + filename)
    for filename,width in (("atlas",512),("blink",256)):
        path = f"portable/nightkey/{filename}.png"
        png(path, (width,32))
        claim(files, path, "nightkey " + filename)
    for filename,width in (("atlas",512),("turn",256)):
        path = f"portable/pourcrew/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pourcrew " + filename)
    for filename,width in (("atlas",512),("walk",256)):
        path = f"portable/tasselrun/{filename}.png"
        png(path, (width,32))
        claim(files, path, "tasselrun " + filename)
    for filename,width in (("atlas",512),("glide",256)):
        path = f"portable/rinkrush/{filename}.png"
        png(path, (width,32))
        claim(files, path, "rinkrush " + filename)
    png("portable/coldrift/atlas.png", (512,32))
    claim(files, "portable/coldrift/atlas.png", "coldrift atlas")
    png("portable/bogplank/atlas.png", (512,32))
    claim(files, "portable/bogplank/atlas.png", "bogplank atlas")
    png("portable/sunkenroad/atlas.png", (512,32))
    claim(files, "portable/sunkenroad/atlas.png", "sunkenroad atlas")
    png("portable/rootrail/atlas.png", (512,32))
    claim(files, "portable/rootrail/atlas.png", "rootrail atlas")
    for filename,width in (("atlas",512),("step",256)):
        path = f"portable/servodash/{filename}.png"
        png(path, (width,32))
        claim(files, path, "servodash " + filename)
    for filename,width in (("atlas",512),("scurry",256)):
        path = f"portable/nibblenook/{filename}.png"
        png(path, (width,32))
        claim(files, path, "nibblenook " + filename)
    for filename,width in (("atlas",512),("pulse",256)):
        path = f"portable/runefall/{filename}.png"
        png(path, (width,32))
        claim(files, path, "runefall " + filename)
    for filename,width in (("atlas",512),("sweep",256)):
        path = f"portable/worklight/{filename}.png"
        png(path, (width,32))
        claim(files, path, "worklight " + filename)
    for filename,width in (("atlas",512),("drum",256)):
        path = f"portable/harpbeat/{filename}.png"
        png(path, (width,32))
        claim(files, path, "harpbeat " + filename)
    for filename,width in (("atlas",512),("wave",256)):
        path = f"portable/thorncamp/{filename}.png"
        png(path, (width,32))
        claim(files, path, "thorncamp " + filename)
    for filename,width in (("atlas",512),("ward",256)):
        path = f"portable/runeveil/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "runeveil " + filename)
    for filename,width in (("atlas",512),("current",256)):
        path = f"portable/foamfall/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "foamfall " + filename)
    for filename,width in (("atlas",512),("traffic",256)):
        path = f"portable/signalbox/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "signalbox " + filename)
    for filename,width in (("atlas",512),("tack",256)):
        path = f"portable/tradegust/{filename}.png"
        png(path, (width,32))
        claim(files, path, "tradegust " + filename)
    for filename,width in (("atlas",512),("swim",256)):
        path = f"portable/breezepod/{filename}.png"
        png(path, (width,32))
        claim(files, path, "breezepod " + filename)
    for filename,width in (("atlas",512),("graze",256)):
        path = f"portable/moorbell/{filename}.png"
        png(path, (width,32))
        claim(files, path, "moorbell " + filename)
    png("portable/ropewalk/atlas.png", (512,32))
    claim(files, "portable/ropewalk/atlas.png", "ropewalk atlas")
    png("portable/lambent/atlas.png", (512,32))
    claim(files, "portable/lambent/atlas.png", "lambent atlas")
    png("portable/drystack/atlas.png", (512,32))
    claim(files, "portable/drystack/atlas.png", "drystack atlas")
    png("portable/pawprint/atlas.png", (512,32))
    claim(files, "portable/pawprint/atlas.png", "pawprint atlas")
    for filename,width in (("atlas",512),("steam",256)):
        path = f"portable/slurpstrip/{filename}.png"
        png(path, (width,32))
        claim(files, path, "slurpstrip " + filename)
    for filename,width in (("atlas",512),("chime",256)):
        path = f"portable/prayerchime/{filename}.png"
        png(path, (width,32))
        claim(files, path, "prayerchime " + filename)
    for filename,width in (("atlas",512),("flash",256)):
        path = f"portable/pulsegrid/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pulsegrid " + filename)
    for filename,width in (("atlas",512),("flight",256)):
        path = f"portable/lureflight/{filename}.png"
        png(path, (width,32))
        claim(files, path, "lureflight " + filename)
    for filename,width in (("atlas",512),("walk",256)):
        path = f"portable/shiftstep/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "shiftstep " + filename)
    for filename,width in (("atlas",512),("work",256)):
        path = f"portable/forgebeat/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "forgebeat " + filename)
    for filename,width in (("atlas",512),("operate",256)):
        path = f"portable/dockdance/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "dockdance " + filename)
    for filename,width in (("atlas",512),("thrust",256)):
        path = f"portable/stardross/{filename}.png"
        png(path, (width,32))
        claim(files, path, "stardross " + filename)
    for filename,width in (("atlas",512),("race",256)):
        path = f"portable/racedash/{filename}.png"
        png(path, (width,32))
        claim(files, path, "racedash " + filename)
    for filename,width in (("atlas",512),("knead",256)):
        path = f"portable/bunbeat/{filename}.png"
        png(path, (width,32))
        claim(files, path, "bunbeat " + filename)
    for filename,width in (("atlas",512),("scan",256)):
        path = f"portable/leaflens/{filename}.png"
        png(path, (width,32))
        claim(files, path, "leaflens " + filename)
    for filename,width in (("atlas",512),("slalom",256)):
        path = f"portable/pistesign/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pistesign " + filename)
    png("portable/canopycord/atlas.png", (512,32))
    claim(files, "portable/canopycord/atlas.png", "canopycord atlas")
    png("portable/pisteturn/atlas.png", (512,32))
    claim(files, "portable/pisteturn/atlas.png", "pisteturn atlas")
    png("portable/spacebelt/atlas.png", (512,32))
    claim(files, "portable/spacebelt/atlas.png", "spacebelt atlas")
    png("portable/skycourse/atlas.png", (512,32))
    claim(files, "portable/skycourse/atlas.png", "skycourse atlas")
    for filename,width in (("atlas",512),("reap",256)):
        path = f"portable/reelcrop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "reelcrop " + filename)
    for filename,width in (("atlas",512),("move",256)):
        path = f"portable/boughbeat/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "boughbeat " + filename)
    for filename,width in (("atlas",512),("play",256)):
        path = f"portable/pitpulse/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "pitpulse " + filename)
    for filename,width in (("atlas",512),("service",256)):
        path = f"portable/orbitfix/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "orbitfix " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/budmail/{filename}.png"
        png(path, (width,32))
        claim(files, path, "budmail " + filename)
    for filename,width in (("atlas",512),("orbit",256)):
        path = f"portable/starpass/{filename}.png"
        png(path, (width,32))
        claim(files, path, "starpass " + filename)
    for filename,width in (("atlas",512),("salute",256)):
        path = f"portable/finflag/{filename}.png"
        png(path, (width,32))
        claim(files, path, "finflag " + filename)
    png("portable/stubblelane/atlas.png", (512,32))
    claim(files, "portable/stubblelane/atlas.png", "stubblelane atlas")
    png("portable/mossletter/atlas.png", (512,32))
    claim(files, "portable/mossletter/atlas.png", "mossletter atlas")
    png("portable/orbitchart/atlas.png", (512,32))
    claim(files, "portable/orbitchart/atlas.png", "orbitchart atlas")
    png("portable/reefrun/atlas.png", (512,32))
    claim(files, "portable/reefrun/atlas.png", "reefrun atlas")
    for filename,width in (("atlas",512),("write",256)):
        path = f"portable/inkfolio/{filename}.png"
        png(path, (width,32))
        claim(files, path, "inkfolio " + filename)
    for filename,width in (("atlas",512),("tick",256)):
        path = f"portable/chimeday/{filename}.png"
        png(path, (width,32))
        claim(files, path, "chimeday " + filename)
    for filename,width in (("atlas",512),("hoisting",256)):
        path = f"portable/forkbeat/{filename}.png"
        png(path, (width,32))
        claim(files, path, "forkbeat " + filename)
    for filename,width in (("atlas",512),("cast",256)):
        path = f"portable/seahex/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "seahex " + filename)
    for filename,width in (("atlas",512),("operate",256)):
        path = f"portable/springtask/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "springtask " + filename)
    for filename,width in (("atlas",512),("breeze",256)):
        path = f"portable/leafloop/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "leafloop " + filename)
    png("portable/quillpath/atlas.png", (512,32))
    claim(files, "portable/quillpath/atlas.png", "quillpath atlas")
    png("portable/brassmesh/atlas.png", (512,32))
    claim(files, "portable/brassmesh/atlas.png", "brassmesh atlas")
    png("portable/stockpath/atlas.png", (512,32))
    claim(files, "portable/stockpath/atlas.png", "stockpath atlas")
    for filename,width in (("atlas",512),("flicker",256)):
        path = f"portable/spookfair/{filename}.png"
        png(path, (width,32))
        claim(files, path, "spookfair " + filename)
    for filename,width in (("atlas",512),("hatching",256)):
        path = f"portable/frillfind/{filename}.png"
        png(path, (width,32))
        claim(files, path, "frillfind " + filename)
    for filename,width in (("atlas",512),("pulsing",256)):
        path = f"portable/powerhit/{filename}.png"
        png(path, (width,32))
        claim(files, path, "powerhit " + filename)
    png("portable/patchrail/atlas.png", (512,32))
    claim(files, "portable/patchrail/atlas.png", "patchrail atlas")
    png("portable/dinospoor/atlas.png", (512,32))
    claim(files, "portable/dinospoor/atlas.png", "dinospoor atlas")
    png("portable/beamgrid/atlas.png", (512,32))
    claim(files, "portable/beamgrid/atlas.png", "beamgrid atlas")
    for filename,width in (("atlas",512),("turning",256)):
        path = f"portable/quayspin/{filename}.png"
        png(path, (width,32))
        claim(files, path, "quayspin " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/swanbow/{filename}.png"
        png(path, (width,32))
        claim(files, path, "swanbow " + filename)
    for filename,width in (("atlas",512),("bubbling",256)):
        path = f"portable/tankview/{filename}.png"
        png(path, (width,32))
        claim(files, path, "tankview " + filename)
    for filename,width in (("atlas",512),("singing",256)):
        path = f"portable/reedjam/{filename}.png"
        png(path, (width,32))
        claim(files, path, "reedjam " + filename)
    for filename,width in (("atlas",512),("charging",256)):
        path = f"portable/sunpulse/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sunpulse " + filename)
    png("portable/skyplank/atlas.png", (512,32))
    claim(files, "portable/skyplank/atlas.png", "skyplank atlas")
    png("portable/reefwall/atlas.png", (512,32))
    claim(files, "portable/reefwall/atlas.png", "reefwall atlas")
    png("portable/lotuswalk/atlas.png", (512,32))
    claim(files, "portable/lotuswalk/atlas.png", "lotuswalk atlas")
    png("portable/sunbus/atlas.png", (512,32))
    claim(files, "portable/sunbus/atlas.png", "sunbus atlas")
    for filename,width in (("atlas",512),("glowing",256)):
        path = f"portable/roseglass/{filename}.png"
        png(path, (width,32))
        claim(files, path, "roseglass " + filename)
    for filename,width in (("atlas",512),("rolling",256)):
        path = f"portable/mesasun/{filename}.png"
        png(path, (width,32))
        claim(files, path, "mesasun " + filename)
    for filename,width in (("atlas",512),("selecting",256)):
        path = f"portable/postrobe/{filename}.png"
        png(path, (width,32))
        claim(files, path, "postrobe " + filename)
    for filename,width in (("atlas",512),("pressing",256)):
        path = f"portable/ramcycle/{filename}.png"
        png(path, (width,32))
        claim(files, path, "ramcycle " + filename)
    for filename,width in (("atlas",512),("erupting",256)):
        path = f"portable/hisspool/{filename}.png"
        png(path, (width,32))
        claim(files, path, "hisspool " + filename)
    for filename,width in (("atlas",512),("flowering",256)):
        path = f"portable/thornbud/{filename}.png"
        png(path, (width,32))
        claim(files, path, "thornbud " + filename)
    for filename,width in (("atlas",512),("venting",256)):
        path = f"portable/steamveil/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "steamveil " + filename)
    for filename,width in (("atlas",512),("enchant",256)):
        path = f"portable/wildcurse/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "wildcurse " + filename)
    for filename,width in (("atlas",512),("focus",256)):
        path = f"portable/menufocus/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "menufocus " + filename)
    png("portable/abbeyclay/atlas.png", (512,32))
    claim(files, "portable/abbeyclay/atlas.png", "abbeyclay atlas")
    png("portable/loomtrim/atlas.png", (512,32))
    claim(files, "portable/loomtrim/atlas.png", "loomtrim atlas")
    png("portable/decksteel/atlas.png", (512,32))
    claim(files, "portable/decksteel/atlas.png", "decksteel atlas")
    png("portable/calcirock/atlas.png", (512,32))
    claim(files, "portable/calcirock/atlas.png", "calcirock atlas")
    for filename,width in (("atlas",512),("flickering",256)):
        path = f"portable/mourning/{filename}.png"
        png(path, (width,32))
        claim(files, path, "mourning " + filename)
    for filename,width in (("atlas",512),("pouring",256)):
        path = f"portable/saffronpot/{filename}.png"
        png(path, (width,32))
        claim(files, path, "saffronpot " + filename)
    for filename,width in (("atlas",512),("buzzing",256)):
        path = f"portable/waxlace/{filename}.png"
        png(path, (width,32))
        claim(files, path, "waxlace " + filename)
    for filename,width in (("atlas",512),("turning",256)):
        path = f"portable/vellumshop/{filename}.png"
        png(path, (width,32))
        claim(files, path, "vellumshop " + filename)
    for filename,width in (("atlas",512),("stamping",256)):
        path = f"portable/farecard/{filename}.png"
        png(path, (width,32))
        claim(files, path, "farecard " + filename)
    for filename,width in (("atlas",512),("blinking",256)):
        path = f"portable/puffinpin/{filename}.png"
        png(path, (width,32))
        claim(files, path, "puffinpin " + filename)
    for filename,width in (("atlas",512),("waving",256)):
        path = f"portable/fjordflag/{filename}.png"
        png(path, (width,32))
        claim(files, path, "fjordflag " + filename)
    for filename,width in (("atlas",512),("shore",256)):
        path = f"portable/wakefoam/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "wakefoam " + filename)
    for filename,width in (("atlas",512),("transit",256)):
        path = f"portable/trackpulse/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "trackpulse " + filename)
    for filename,width in (("atlas",512),("magic",256)):
        path = f"portable/inkspell/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "inkspell " + filename)
    for filename,width in (("atlas",512),("garden",256)):
        path = f"portable/apiarydance/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "apiarydance " + filename)
    png("portable/lanternpier/atlas.png", (512,32))
    claim(files, "portable/lanternpier/atlas.png", "lanternpier atlas")
    png("portable/bookmaze/atlas.png", (512,32))
    claim(files, "portable/bookmaze/atlas.png", "bookmaze atlas")
    png("portable/pollenbend/atlas.png", (512,32))
    claim(files, "portable/pollenbend/atlas.png", "pollenbend atlas")
    png("portable/coppertram/atlas.png", (512,32))
    claim(files, "portable/coppertram/atlas.png", "coppertram atlas")
    for filename,width in (("atlas",512),("bubbling",256)):
        path = f"portable/copperwort/{filename}.png"
        png(path, (width,32))
        claim(files, path, "copperwort " + filename)
    for filename,width in (("atlas",512),("swinging",256)):
        path = f"portable/shoesign/{filename}.png"
        png(path, (width,32))
        claim(files, path, "shoesign " + filename)
    for filename,width in (("atlas",512),("calling",256)):
        path = f"portable/pondsong/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pondsong " + filename)
    for filename,width in (("atlas",512),("flutter",256)):
        path = f"portable/wingglass/{filename}.png"
        png(path, (width,32))
        claim(files, path, "wingglass " + filename)
    for filename,width in (("atlas",512),("unfolding",256)):
        path = f"portable/goldpollen/{filename}.png"
        png(path, (width,32))
        claim(files, path, "goldpollen " + filename)
    for filename,width in (("atlas",512),("honking",256)):
        path = f"portable/flockfeed/{filename}.png"
        png(path, (width,32))
        claim(files, path, "flockfeed " + filename)
    for filename,width in (("atlas",512),("reaction",256)):
        path = f"portable/retortfire/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "retortfire " + filename)
    for filename,width in (("atlas",512),("courtyard",256)):
        path = f"portable/stablebell/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "stablebell " + filename)
    for filename,width in (("atlas",512),("marsh",256)):
        path = f"portable/fenlight/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "fenlight " + filename)
    for filename,width in (("atlas",512),("silken",256)):
        path = f"portable/silkhalo/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "silkhalo " + filename)
    png("portable/copperflow/atlas.png", (512,32))
    claim(files, "portable/copperflow/atlas.png", "copperflow atlas")
    png("portable/coachyard/atlas.png", (512,32))
    claim(files, "portable/coachyard/atlas.png", "coachyard atlas")
    png("portable/rushway/atlas.png", (512,32))
    claim(files, "portable/rushway/atlas.png", "rushway atlas")
    png("portable/wingpath/atlas.png", (512,32))
    claim(files, "portable/wingpath/atlas.png", "wingpath atlas")
    for filename,width in (("atlas",512),("diving",256)):
        path = f"portable/sealwake/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sealwake " + filename)
    for filename,width in (("atlas",512),("drifting",256)):
        path = f"portable/pinkwind/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pinkwind " + filename)
    for filename,width in (("atlas",512),("picking",256)):
        path = f"portable/saffronwind/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "saffronwind " + filename)
    for filename,width in (("atlas",512),("flocking",256)):
        path = f"portable/meadowmarch/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "meadowmarch " + filename)
    for filename,width in (("atlas",512),("polar",256)):
        path = f"portable/frostsurf/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "frostsurf " + filename)
    for filename,width in (("atlas",512),("spring",256)):
        path = f"portable/petalrain/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "petalrain " + filename)
    png("portable/crocusspring/atlas.png", (512,32))
    claim(files, "portable/crocusspring/atlas.png", "crocusspring atlas")
    png("portable/grassrun/atlas.png", (512,32))
    claim(files, "portable/grassrun/atlas.png", "grassrun atlas")
    png("portable/icefault/atlas.png", (512,32))
    claim(files, "portable/icefault/atlas.png", "icefault atlas")
    png("portable/cherrystone/atlas.png", (512,32))
    claim(files, "portable/cherrystone/atlas.png", "cherrystone atlas")
    for filename,width in (("atlas",512),("surfacing",256)):
        path = f"portable/lostpage/{filename}.png"
        png(path, (width,32))
        claim(files, path, "lostpage " + filename)
    for filename,width in (("atlas",512),("swaying",256)):
        path = f"portable/airchord/{filename}.png"
        png(path, (width,32))
        claim(files, path, "airchord " + filename)
    for filename,width in (("atlas",512),("flicker",256)):
        path = f"portable/lotlight/{filename}.png"
        png(path, (width,32))
        claim(files, path, "lotlight " + filename)
    for filename,width in (("atlas",512),("nibbling",256)):
        path = f"portable/nutcrack/{filename}.png"
        png(path, (width,32))
        claim(files, path, "nutcrack " + filename)
    png("portable/tidegate/atlas.png", (512,32))
    claim(files, "portable/tidegate/atlas.png", "tidegate atlas")
    png("portable/skyspan/atlas.png", (512,32))
    claim(files, "portable/skyspan/atlas.png", "skyspan atlas")
    png("portable/neonlane/atlas.png", (512,32))
    claim(files, "portable/neonlane/atlas.png", "neonlane atlas")
    png("portable/oaklink/atlas.png", (512,32))
    claim(files, "portable/oaklink/atlas.png", "oaklink atlas")
    for filename,width in (("atlas",512),("decipher",256)):
        path = f"portable/tidecipher/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "tidecipher " + filename)
    for filename,width in (("atlas",512),("resonate",256)):
        path = f"portable/windchord/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "windchord " + filename)
    for filename,width in (("atlas",512),("project",256)):
        path = f"portable/reelpad/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "reelpad " + filename)
    for filename,width in (("atlas",512),("prompt",256)):
        path = f"portable/acornhop/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "acornhop " + filename)
    for filename,width in (("atlas",512),("ripening",256)):
        path = f"portable/sungrape/{filename}.png"
        png(path, (width,32))
        claim(files, path, "sungrape " + filename)
    for filename,width in (("atlas",512),("waltzing",256)):
        path = f"portable/ribbonvalse/{filename}.png"
        png(path, (width,32))
        claim(files, path, "ribbonvalse " + filename)
    for filename,width in (("atlas",512),("scuttling",256)):
        path = f"portable/shellsprint/{filename}.png"
        png(path, (width,32))
        claim(files, path, "shellsprint " + filename)
    for filename,width in (("atlas",512),("dripping",256)):
        path = f"portable/chillcone/{filename}.png"
        png(path, (width,32))
        claim(files, path, "chillcone " + filename)
    png("portable/vineline/atlas.png", (512,32))
    claim(files, "portable/vineline/atlas.png", "vineline atlas")
    png("portable/rubyrunner/atlas.png", (512,32))
    claim(files, "portable/rubyrunner/atlas.png", "rubyrunner atlas")
    png("portable/tidefoam/atlas.png", (512,32))
    claim(files, "portable/tidefoam/atlas.png", "tidefoam atlas")
    png("portable/mintaisle/atlas.png", (512,32))
    claim(files, "portable/mintaisle/atlas.png", "mintaisle atlas")
    for filename,width in (("atlas",512),("growing",256)):
        path = f"portable/winerywind/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "winerywind " + filename)
    for filename,width in (("atlas",512),("gleaming",256)):
        path = f"portable/waltzlight/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "waltzlight " + filename)
    for filename,width in (("atlas",512),("tide",256)):
        path = f"portable/tidalstep/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "tidalstep " + filename)
    for filename,width in (("atlas",512),("fizzing",256)):
        path = f"portable/sodafizz/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "sodafizz " + filename)
    for filename,width in (("atlas",512),("hopping",256)):
        path = f"portable/bushtrail/{filename}.png"
        png(path, (width,32))
        claim(files, path, "bushtrail " + filename)
    for filename,width in (("atlas",512),("turning",256)):
        path = f"portable/tallycoin/{filename}.png"
        png(path, (width,32))
        claim(files, path, "tallycoin " + filename)
    for filename,width in (("atlas",512),("spinning",256)):
        path = f"portable/seavolt/{filename}.png"
        png(path, (width,32))
        claim(files, path, "seavolt " + filename)
    for filename,width in (("atlas",512),("kindling",256)):
        path = f"portable/hearthwing/{filename}.png"
        png(path, (width,32))
        claim(files, path, "hearthwing " + filename)
    for filename,width in (("atlas",512),("charting",256)):
        path = f"portable/mapquay/{filename}.png"
        png(path, (width,32))
        claim(files, path, "mapquay " + filename)
    png("portable/gumtrail/atlas.png", (512,32))
    claim(files, "portable/gumtrail/atlas.png", "gumtrail atlas")
    png("portable/vaultband/atlas.png", (512,32))
    claim(files, "portable/vaultband/atlas.png", "vaultband atlas")
    png("portable/seaexport/atlas.png", (512,32))
    claim(files, "portable/seaexport/atlas.png", "seaexport atlas")
    png("portable/coalflight/atlas.png", (512,32))
    claim(files, "portable/coalflight/atlas.png", "coalflight atlas")
    png("portable/inking/atlas.png", (512,32))
    claim(files, "portable/inking/atlas.png", "inking atlas")
    for filename,width in (("atlas",512),("foraging",256)):
        path = f"portable/bushdance/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "bushdance " + filename)
    for filename,width in (("atlas",512),("trading",256)):
        path = f"portable/tallies/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "tallies " + filename)
    for filename,width in (("atlas",512),("operating",256)):
        path = f"portable/windwatch/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "windwatch " + filename)
    for filename,width in (("atlas",512),("rising",256)):
        path = f"portable/fireplume/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "fireplume " + filename)
    for filename,width in (("atlas",512),("mapping",256)):
        path = f"portable/mapmarks/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "mapmarks " + filename)
    for filename,width in (("atlas",512),("pulsing",256)):
        path = f"portable/riftlife/{filename}.png"
        png(path, (width,32))
        claim(files, path, "riftlife " + filename)
    for filename,width in (("atlas",512),("wading",256)):
        path = f"portable/pinknest/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pinknest " + filename)
    for filename,width in (("atlas",512),("spinning",256)):
        path = f"portable/airsign/{filename}.png"
        png(path, (width,32))
        claim(files, path, "airsign " + filename)
    png("portable/hotrift/atlas.png", (512,32))
    claim(files, "portable/hotrift/atlas.png", "hotrift atlas")
    png("portable/bellreef/atlas.png", (512,32))
    claim(files, "portable/bellreef/atlas.png", "bellreef atlas")
    png("portable/mudflat/atlas.png", (512,32))
    claim(files, "portable/mudflat/atlas.png", "mudflat atlas")
    png("portable/piersign/atlas.png", (512,32))
    claim(files, "portable/piersign/atlas.png", "piersign atlas")
    for filename,width in (("atlas",512),("venting",256)):
        path = f"portable/heatwave/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "heatwave " + filename)
    for filename,width in (("atlas",512),("drifting",256)):
        path = f"portable/driftbell/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "driftbell " + filename)
    for filename,width in (("atlas",512),("feeding",256)):
        path = f"portable/flockstep/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "flockstep " + filename)
    for filename,width in (("atlas",512),("signaling",256)):
        path = f"portable/skytaxi/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "skytaxi " + filename)
    for filename,width in (("atlas",512),("stitching",256)):
        path = f"portable/pinwheel/{filename}.png"
        png(path, (width,32))
        claim(files, path, "pinwheel " + filename)
    for filename,width in (("atlas",512),("flapping",256)):
        path = f"portable/fangcrest/{filename}.png"
        png(path, (width,32))
        claim(files, path, "fangcrest " + filename)
    for filename,width in (("atlas",512),("bathing",256)):
        path = f"portable/soakfruit/{filename}.png"
        png(path, (width,32))
        claim(files, path, "soakfruit " + filename)
    png("portable/threadway/atlas.png", (512,32))
    claim(files, "portable/threadway/atlas.png", "threadway atlas")
    png("portable/garnetrun/atlas.png", (512,32))
    claim(files, "portable/garnetrun/atlas.png", "garnetrun atlas")
    png("portable/wingpipe/atlas.png", (512,32))
    claim(files, "portable/wingpipe/atlas.png", "wingpipe atlas")
    png("portable/bathrun/atlas.png", (512,32))
    claim(files, "portable/bathrun/atlas.png", "bathrun atlas")
    for filename,width in (("atlas",512),("sewing",256)):
        path = f"portable/quiltplay/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "quiltplay " + filename)
    for filename,width in (("atlas",512),("haunting",256)):
        path = f"portable/veillight/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "veillight " + filename)
    for filename,width in (("atlas",512),("flying",256)):
        path = f"portable/batroost/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "batroost " + filename)
    for filename,width in (("atlas",512),("soaking",256)):
        path = f"portable/spafoam/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "spafoam " + filename)
    for filename,width in (("atlas",512),("scoring",256)):
        path = f"portable/bullseye/{filename}.png"
        png(path, (width,32))
        claim(files, path, "bullseye " + filename)
    for filename,width in (("atlas",512),("tumbling",256)):
        path = f"portable/dojostar/{filename}.png"
        png(path, (width,32))
        claim(files, path, "dojostar " + filename)
    for filename,width in (("atlas",512),("rotating",256)):
        path = f"portable/skaterink/{filename}.png"
        png(path, (width,32))
        claim(files, path, "skaterink " + filename)
    png("portable/targetlane/atlas.png", (512,32))
    claim(files, "portable/targetlane/atlas.png", "targetlane atlas")
    png("portable/matseam/atlas.png", (512,32))
    claim(files, "portable/matseam/atlas.png", "matseam atlas")
    png("portable/iceribbon/atlas.png", (512,32))
    claim(files, "portable/iceribbon/atlas.png", "iceribbon atlas")
    png("portable/crowdpath/atlas.png", (512,32))
    claim(files, "portable/crowdpath/atlas.png", "crowdpath atlas")
    for filename,width in (("atlas",512),("scoring",256)):
        path = f"portable/arrowmark/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "arrowmark " + filename)
    for filename,width in (("atlas",512),("training",256)):
        path = f"portable/formstep/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "formstep " + filename)
    for filename,width in (("atlas",512),("gliding",256)):
        path = f"portable/bladeglint/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "bladeglint " + filename)
    for filename,width in (("atlas",512),("cheering",256)):
        path = f"portable/crowdcheer/{filename}.png"
        png(path, (width,512 if width==256 else 32))
        claim(files, path, "crowdcheer " + filename)
    for filename,width in (("atlas",512),("unfold",256)):
        path = f"portable/crowpen/{filename}.png"
        png(path, (width,32))
        claim(files, path, "crowpen " + filename)
    for filename,width in (("atlas",512),("hoisting",256)):
        path = f"portable/liftpanel/{filename}.png"
        png(path, (width,32))
        claim(files, path, "liftpanel " + filename)
    saltspur = "portable/saltspur/atlas.png"
    png(saltspur, (512,32))
    claim(files, saltspur, "saltspur atlas")
    food = "portable/pantry/atlas.png"
    png(food, (512,32))
    claim(files, food, "pantry atlas")
    trades = "portable/hearthmarks/atlas.png"
    png(trades, (256,32))
    claim(files, trades, "hearthmarks atlas")
    for name, (index, version) in COLLECTIONS.items():
        records = read(Path("catalog") / index)
        if not records:
            raise ValueError(f"Empty collection {name}")
        stem = f"{name}-v{version}"
        sheets = [folder / (stem + suffix + ".png")
                  for folder in (Path("showcase"), Path("previews"))
                  for suffix in ("-contact-sheet", "-showcase")
                  if (folder / (stem + suffix + ".png")).is_file()]
        if len(sheets) != 1:
            raise ValueError(f"Expected one review image for {stem}, got {sheets}")
        collections[name] = dict(count=len(records), version=version, sheet=base+str(sheets[0]))
        for key, record in records.items():
            check_record(key, record)
            if key != name+"."+record["subcategory"]:
                raise ValueError(f"ID mismatch for {key}")
            path = record["file"]
            if path.endswith(".glb") and name != "cinderfair":
                if not model_path(path) or path.split("/")[1] != name:
                    raise ValueError(f"Bad model path for {key}")
            if path.endswith(".png"):
                if not pixel_path(path) or path.split("/")[1] != name:
                    raise ValueError(f"Bad pixel path for {key}")
            preview = record["preview"]
            claim(files, path, key)
            claim(previews, preview, key)
            data = Path(path).read_bytes()
            digest = sha256(data).hexdigest()
            if digest != record["sha256"]:
                raise ValueError(f"Stale digest for {key}")
            png(preview, tuple(record.get("dimensions_px", (448,448))))
            if name == "cinderfair":
                tested[digest] = record["tested"]
            assets[key] = dict(file=base+quote(path), preview=base+quote(preview),
                               bytes=len(data), sha256=digest, license=record["license"],
                               source=record["source"], provenance=record["provenance"],
                               version=record["version"], recorded_tests=record["tested"])
    actual = {p.as_posix() for p in Path("portable").rglob("*") if p.is_file()}
    same("Portable files", files, actual)
    if tested != read("catalog/tested.json"):
        raise ValueError("Cinderfair test evidence does not match the current asset hashes")
    return dict(collections=collections, assets=assets)


def main():
    commit = os.environ["GITHUB_SHA"]
    base = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/blob/{commit}/"
    report = audit(base)
    titles = json.loads(Path("collection_names.json").read_text(encoding="utf8"))
    report["commit"] = commit
    target = Path("build/inventory.json")
    target.parent.mkdir(exist_ok=True)
    lines = [f"## {len(report['assets'])} committed assets verified", ""]
    for name, entry in report["collections"].items():
        entry["title"] = titles[name]
        lines.append(f"- [{titles[name]} {entry['version']}]({entry['sheet']}) · {entry['count']} assets")
    lines.append("\nRecorded engine evidence only. No engine or Studio session runs in this job.")
    target.write_text(json.dumps(report, sort_keys=True, indent=2)+"\n")
    summary = "\n".join(lines)
    print(summary)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
        print(summary, file=stream)


if __name__ == "__main__":
    main()
