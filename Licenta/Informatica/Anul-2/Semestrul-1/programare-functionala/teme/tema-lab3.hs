--1 a
verifL :: [Int] -> Bool
verifL x = length x `mod` 2 == 0 

--1 b
takefinal :: [Int]-> Int-> [Int] 
takefinal x n = drop(length l -n ) l

--1 c
remove :: [Int] -> Int -> [Int]
remove xs n = take n xs ++ drop (n + 1) xs


--2 a
myreplicate :: Int -> a -> [a]
myreplicate n v = 
    | n <= 0    = []
    | otherwise = v : myreplicate (n - 1) v

--2 b
sumImp :: [Int] -> Int
sumImp [] = 0
sumImp (x:xs)
  | odd x = x + sumImp xs
  | otherwise = sumImp xs

--2 c
totalLen :: [String] -> Int
totalLen [] = 0
totalLen (s:ss)
  | not (null s) && head s == 'A' = length s + totalLen ss
  | otherwise = totalLen ss

--3
palindrom :: String -> Bool
palindrom s = s == reverse s

vocale :: String -> Int
vocale [] = 0
vocale (c:cs)
    | c `elem` "aeiouAEIOU" = 1 + vocale cs 
    | otherwise = vocale cs

nrVocale :: [String] -> Int
nrVocale [] = 0
nrVocale (s:ss)
    | palindrom s = vocale s + nrVocale ss
    | otherwise = nrVocale ss

--4
f :: Int -> [Int] -> [Int]
f _ [] = []
f n (x:xs)
    | even x = x : n : f n xs
    | otherwise = x : f n xs

--5
divizori :: Int -> [Int]
divizori n = [d | d <- [1..n], n `mod` d == 0]

--6
listadiv :: [Int] -> [[Int]]
listadiv xs = [divizori x | x <- xs]

--7
inIntervalRec :: Int -> Int -> [Int] -> [Int]
inIntervalRec _ _ [] = []
inIntervalRec lo hi (x:xs)
    | x >= lo && x <= hi = x : inIntervalRec lo hi xs
    | otherwise = inIntervalRec lo hi xs

inIntervalComp :: Int -> Int -> [Int] -> [Int]
inIntervalComp lo hi xs = [x | x <- xs, x >= lo && x <= hi]

--8
pozitiveRec :: [Int] -> Int
pozitiveRec [] = 0
pozitiveRec (x:xs)
    | x > 0 = 1 + pozitiveRec xs
    | otherwise = pozitiveRec xs

pozitiveComp :: [Int] -> Int
pozitiveComp xs = length [x | x <- xs, x > 0]



--9
pozitiiImpareRec :: [Int] -> [Int]
pozitiiImpareRec xs = helper 0 xs
    where
        helper _ [] = []
        helper idx (y:ys)
        | odd y = idx : helper (idx + 1) ys
        | otherwise = helper (idx + 1) ys

pozitiiImpareComp :: [Int] -> [Int]
pozitiiImpareComp xs = [idx | (idx, x) <- zip [0..] xs, odd x]

--10
multDigitsRec :: String -> Int
multDigitsRec [] = 1
multDigitsRec (c:cs)
    | isDigit c = digitToInt c * multDigitsRec cs
    | otherwise = multDigitsRec cs

multDigitsComp :: String -> Int
multDigitsComp str = product [digitToInt c | c <- str, isDigit c]



--11
permutari :: [a] -> [[a]]
permutari []     = [[]]
permutari (x:xs) = [take i p ++ [x] ++ drop i p | p <- permutari xs, i <- [0 .. length p]]

--13
aranjamente :: [a] -> Int -> [[a]]
aranjamente xs k = [p | c <- combinari xs k, p <- permutari c]
