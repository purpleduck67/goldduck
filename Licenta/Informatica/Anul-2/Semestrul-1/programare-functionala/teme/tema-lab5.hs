--1
patrate_impare :: [Int] -> Int
patrate_impare = foldr (+) 0 . map(^2) . filter odd

--2
verif_lista :: [Bool] -> Bool
verif_lista = foldr (&&) True


--3
allVerifies :: (Int -> Bool) -> [Int] -> Bool
--allVerifies param = foldr (&&) True . map param

allVerifies param list = foldr (\x acc -> param x && acc) True list

--4
anyVerifies :: (Int-> Bool)-> [Int]-> Bool
--anyVerifies param = foldr (||) True . map param
anyVerifies param list = foldr (\x acc -> param x || acc) True list




--5
mapFoldr :: (a -> b) -> [a] -> [b]
mapFoldr f l = foldr op u l
   where 
      op :: a -> [b]  -> [b] 
      op x acc = f x : acc
      u :: [b] 
      u = []

mapFoldr f l = foldr (\ x acc -> f x : acc) [] l


filterFoldr :: (a -> Bool) -> [a] -> [a]
filtterFoldr f = foldr(\ x acc -> if f x then x : acc else acc) [] 




--6
listToInt :: [Int] -> Int
listToInt = foldl x 0 where x xs cifra = xs * 10 + cifra




--7
--a
rmChar :: Char -> String -> String
rmChar c = filter (/= c)


--b
rmCharsRec :: String-> String-> String
rmCharsRec (char:chars) word = rmCharsRec chars (rmChar char word)


--c
rmCharsFold :: String-> String-> String
rmCharsFold char word = foldr rmChar word char 




--8
myReverse :: [Int] -> [Int]
myReverse = foldl f [] where f acc x = x : acc