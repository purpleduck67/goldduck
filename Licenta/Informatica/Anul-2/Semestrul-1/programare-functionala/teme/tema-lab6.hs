data Fruct
  = Mar String Bool
  | Portocala String Int

ionatanFaraVierme, goldenCuVierme, portocalaSicilia10 :: Fruct
ionatanFaraVierme = Mar "Ionatan" False
goldenCuVierme = Mar "Golden Delicious" True
portocalaSicilia10 = Portocala "Sanguinello" 10

listaFructe :: [Fruct]
listaFructe =
  [ ionatanFaraVierme
  , portocalaSicilia10
  , Portocala "Valencia" 22
  , goldenCuVierme
  , Portocala "Sanguinello" 15
  , Portocala "Moro" 12
  , Portocala "Tarocco" 3
  , Portocala "Moro" 12
  , Portocala "Valencia" 2
  , Mar "Golden Delicious" False
  , Mar "Golden" False
  , Mar "Golden" True
  ]

ePortocalaDeSicilia :: Fruct -> Bool
ePortocalaDeSicilia (Portocala soi _) =
  soi `elem` ["Tarocco", "Moro", "Sanguinello"]
ePortocalaDeSicilia (Mar _ _) = False

nrFeliiSicilia :: [Fruct] -> Int
nrFeliiSicilia fructe =
  sum [felii | fruct@(Portocala _ felii) <- fructe, ePortocalaDeSicilia fruct]

nrMereViermi :: [Fruct] -> Int
nrMereViermi fructe = length [() | Mar _ True <- fructe]

type NumeA = String
type Rasa = String

data Animal = Pisica NumeA | Caine NumeA Rasa
  deriving Show

vorbeste :: Animal -> String
vorbeste (Pisica _) = "Meow!"
vorbeste (Caine _ _) = "Woof!"

rasa :: Animal -> Maybe String
rasa (Pisica _) = Nothing
rasa (Caine _ rasaCainelui) = Just rasaCainelui

data Linie = L [Int]
  deriving Show

data Matrice = M [Linie]
  deriving Show

verifica :: Matrice -> Int -> Bool
verifica (M linii) n =
  foldr (\(L valori) rest -> sum valori == n && rest) True linii

doarPozN :: Matrice -> Int -> Bool
doarPozN (M linii) n =
  all (all (> 0)) [valori | L valori <- linii, length valori == n]

corect :: Matrice -> Bool
corect (M []) = True
corect (M (L prima : linii)) =
  all (\(L valori) -> length valori == length prima) linii

data Directie = N | NE | E | SE | S | SV | V | NV
  deriving (Enum, Show)

data Turtle = Turtle (Int, Int) Directie
  deriving Show

data Action = Step | Turn | Seq Command Command
  deriving Show

data Command = Do Action | Repeat Int Action | Wait
  deriving Show

executaActiune :: Turtle -> Action -> Turtle
executaActiune (Turtle (x, y) directie) Step =
  Turtle (x + dx, y + dy) directie
  where
    (dx, dy) = case directie of
      N  -> (0, 1)
      NE -> (1, 1)
      E  -> (1, 0)
      SE -> (1, -1)
      S  -> (0, -1)
      SV -> (-1, -1)
      V  -> (-1, 0)
      NV -> (-1, 1)
executaActiune (Turtle pozitie NV) Turn = Turtle pozitie N
executaActiune (Turtle pozitie directie) Turn =
  Turtle pozitie (succ directie)
executaActiune turtle (Seq prima aDoua) =
  executaComanda (executaComanda turtle prima) aDoua

executaComanda :: Turtle -> Command -> Turtle
executaComanda turtle (Do actiune) = executaActiune turtle actiune
executaComanda turtle (Repeat n actiune) =
  foldl executaActiune turtle (replicate n actiune)
executaComanda turtle Wait = turtle

getPizza :: Turtle -> [Command] -> (Int, Int)
getPizza turtle comenzi = pozitie
  where
    Turtle pozitie _ = foldl executaComanda turtle comenzi

agregaComenzi :: [Command] -> Command
agregaComenzi = foldr (\comanda rest -> Do (Seq comanda rest)) Wait
