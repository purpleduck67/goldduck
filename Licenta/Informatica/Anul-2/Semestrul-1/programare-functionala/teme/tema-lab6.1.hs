data Fruct
  = Mar String Bool
  | Portocala String Int

ionatanFaraVierme = Mar "Ionatan" False
goldenCuVierme = Mar "Golden Delicious" True
portocalaSicilia10 = Portocala "Sanguinello" 10
listaFructe = [Mar "Ionatan" False,
                Portocala "Sanguinello" 10,
                Portocala "Valencia" 22,
                Mar "Golden Delicious" True,
                Portocala "Sanguinello" 15,
                Portocala "Moro" 12,
                Portocala "Tarocco" 3,
                Portocala "Moro" 12,
                Portocala "Valencia" 2,
                Mar "Golden Delicious" False,
                Mar "Golden" False,
                Mar "Golden" True]
--1 
--a)
ePortocalaDeSicilia :: Fruct -> Bool
ePortocalaDeSicilia (Portocala soi _) = soi `elem` ["Tarocco", "Moro", "Sanguinello"]
ePortocalaDeSicilia (Mar _ _) = False

--b)
nrFeliiSicilia :: [Fruct] -> Int
nrFeliiSicilia fructe =sum [ nr_felii | fruct@(Portocala _ nr_felii) <- fructe , ePortocalaDeSicilia fruct]
-- deci se face un fel de for loop cu sum[], iar in [] iar numarul de felii din portocala _ _, obiectul portocala il salvez in fruct cu 
-- fruct@(<data type>) <- <listsa>
-- ca mai apoi sa il parsez in functie

--c)
nrMereViermi :: [Fruct] -> Int
nrMereViermi fructe = length[mar |mar@(Mar _ True) <- fructe]


--2
type NumeA = String
type Rasa = String
data Animal = Pisica NumeA | Caine NumeA Rasa
    deriving Show

--a) numeA si rasa sunt constr de tip iar animal e tip data

--b)
vorbeste :: Animal -> String
vorbeste (Pisica _) = "meow!"
vorbeste (Caine _ _) = "woof!" 

--c)
rasa :: Animal -> Maybe String
rasa (Pisica _) = Nothing
rasa (Caine _ rasa) = Just rasa


--3
data Linie = L [Int]
   deriving Show
data Matrice = M [Linie]
   deriving Show


--a)
verifica :: Matrice -> Int -> Bool
verifica (M linii) n = foldr (\(L valori) rest -> sum valori == n && rest) True linii  

--b)
doarpozN :: Matrice -> Int -> Bool
doarpozN (M linii) n = all(all(>0)) [valori | L valori <- linii, length valori ==n ]


--c)
corect :: Matrice -> Bool
corect (M (L prima_linie : linii)) = all( \(L valori) -> length valori == length prima_linie) linii 