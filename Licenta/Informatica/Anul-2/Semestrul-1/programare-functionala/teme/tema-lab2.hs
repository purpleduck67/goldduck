myInt = 31415926535897932384626433832795028841971693993751058209749445923

double :: Integer -> Integer
double x = x+x

--maxim :: Integer -> Integer -> Integer
maxim x y = if (x > y)
               then x
          else y

max3 x y z = let
             u = maxim x y
             in (maxim  u z)

eeny :: Integer -> String
eeny = undefined

    
-- 6 c)

factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n* factorial (n-1)

--6 d)

verificare :: Integer -> Integer -> Bool
verificare x y = if (x>y*2) then True else False

-- 6 e)

--max_elem :: [Integer] -> Integer


-- 7

poly :: Double -> Double -> Double -> Double -> Double
poly a b c x = a*x^2+b*x+c


--8
fizzbuzz :: Integer -> String
fizzbuzz x = if x `mod` 15 == 0
        then "FizzBuzz"
        else if x `mod` 3 == 0
            then "Fizz"
            else if x `mod` 5 == 0
                then "Buzz"
                else show x


fizzbuzz2 :: Integer -> String
fizzbuzz2 x
  | x `mod` 15 == 0 = "FizzBuzz"
  | x `mod` 3  == 0 = "Fizz"
  | x `mod` 5  == 0 = "Buzz"
  | otherwise       = show x


fibonacciCazuri :: Integer -> Integer
fibonacciCazuri n
    | n < 2     = n
    | otherwise = fibonacciCazuri (n - 1) + fibonacciCazuri (n - 2)
    
fibonacciEcuational :: Integer -> Integer
fibonacciEcuational 0 = 0
fibonacciEcuational 1 = 1
fibonacciEcuational n =
    fibonacciEcuational (n - 1) + fibonacciEcuational (n - 2)

--9
tribonacci :: Integer -> Integer
tribonacci 1 = 1
tribonacci 2 = 1
tribonacci 3 = 2
tribonacci n = tribonacci (n-1) + tribonacci(n-2) + tribonacci (n-3)

tribonacciCazuri ::Integer -> Integer
tribonacciCazuri n 
    | n < 3 = 1
    | n == 3 = 2
    | otherwise = tribonacci (n-1) + tribonacci(n-2) + tribonacci (n-3)

--10

binomial :: Integer -> Integer -> Integer
binomial n k 
    | k==0 =1
    | n==0 =0
    | otherwise = binomial (n-1) k + binomial n (k-1)

--11 a)
sumN :: Integer -> Integer
sumN 0 = 0
sumN n =n+sumN (n-1)

--11 b)
putere :: Integer -> Integer -> Integer
putere x 0 = 1
putere x y = x* putere x (y-1)

--11 c)
inmultire :: Integer -> Integer -> Integer
inmultire x 0 = 0
inmultire x y = x+ inmultire x (y-1)

--11 d)
cifre :: Integer -> Integer
cifre 0 = 0
cifre x = x `mod` 10 + cifre(x `div` 10)

--bonus a)

nr_cifre :: Integer -> Integer
nr_cifre 0=0
nr_cifre x = 1+nr_cifre(x`div`10)

--bonus b)
prod_cifre_pare :: Integer -> Integer
prod_cifre_pare 0=1
prod_cifre_pare x = if (x `mod` 2 == 0) then (x`mod`10)*prod_cifre_pare(x`div`10) else prod_cifre_pare(x`div`10)

-- bonus c)
oglindit :: Integer -> Integer
oglindit 0=0
oglindit x = (x `mod` 10)*(10^(nr_cifre y)) + y
  where 
    y = oglindit(x`div`10)



--bonus d)
--prim :: Integer -> Bool



--bonus e)
nr_aparitii :: Integer -> Integer -> Integer
nr_aparitii 0 cifra = 0
nr_aparitii nr cifra = if nr `mod` 10 == cifra then 1+nr_aparitii (nr`div`10) cifra else nr_aparitii (nr`div`10) cifra 

--bonus f)
sterge :: Integer -> Integer -> Integer
sterge n c
    | c < 0 || c > 9 = error "Parametrul c nu este o cifra!"
    | n == 0         = 0
    | otherwise      = elimina n
    where
        elimina 0 = 0
        elimina x
            | x`div`10 == c = elimina x`mod`10
            | otherwise   = elimina x`mod`10 * 10 + x`div`10