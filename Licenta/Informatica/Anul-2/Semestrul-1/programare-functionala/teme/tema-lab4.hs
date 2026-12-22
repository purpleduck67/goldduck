--2
factori :: Int -> [Int]
factori n = [d | d <- [1..n], n `mod` d == 0]



--3
prim :: Int -> Bool
prim n = factori n == [1, n]


--4
numerePrime :: Int -> [Int]
numerePrime n = [x | x <- [2..n], prim x]


--5
myzip3 :: [Int] -> [Int] -> [Int] -> [(Int, Int, Int)]
myzip3 (x:xs) (y:ys) (z:zs) = (x, y, z) : myzip3 xs ys zs
myzip3 _ _ _ = []


-- --6
-- firstEl :: [(a, b)] -> [a]
-- firstEl = map ()