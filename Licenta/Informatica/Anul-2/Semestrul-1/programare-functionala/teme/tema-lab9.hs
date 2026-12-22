import qualified Data.List as List

--1
class Collection c where
  empty :: c key value
  singleton :: key -> value -> c key value
  insert :: Ord key => key -> value -> c key value -> c key value
  clookup :: Ord key => key -> c key value -> Maybe value
  delete :: Ord key => key -> c key value -> c key value

  keys :: c key value -> [key]
  keys = map fst . toList

  values :: c key value -> [value]
  values = map snd . toList

  toList :: c key value -> [(key, value)]

  fromList :: Ord key => [(key, value)] -> c key value
  fromList = List.foldl' (\colectie (cheie, valoare) -> insert cheie valoare colectie) empty





--2
newtype PairList k v = PairList { getPairList :: [(k, v)] }
  deriving (Eq, Show)


instance Collection PairList where
  empty = PairList []
  singleton cheie valoare = PairList [(cheie, valoare)]
  insert cheie valoare colectie = PairList ((cheie, valoare) : getPairList (delete cheie colectie))
  clookup cheie (PairList perechi) = lookup cheie perechi
  delete cheie (PairList perechi) = PairList (filter (\(k, _) -> k /= cheie) perechi)
  toList = getPairList



--3
data SearchTree key value
  = Empty | BNode (SearchTree key value) key (Maybe value) (SearchTree key value)
  deriving (Eq, Show)



instance Collection SearchTree where
  empty = Empty
  singleton cheie valoare = BNode Empty cheie (Just valoare) Empty


--inserare
  insert cheie valoare Empty = singleton cheie valoare
  insert cheie valoare (BNode stanga k v dreapta)
    | cheie < k = BNode (insert cheie valoare stanga) k v dreapta
    | cheie > k = BNode stanga k v (insert cheie valoare dreapta)
    | otherwise = BNode stanga k (Just valoare) dreapta


--cautare
  clookup _ Empty = Nothing
  clookup cheie (BNode stanga k v dreapta)
    | cheie < k = clookup cheie stanga
    | cheie > k = clookup cheie dreapta
    | otherwise = v

    
--stergere
  delete _ Empty = Empty
  delete cheie (BNode stanga k v dreapta)
    | cheie < k = BNode (delete cheie stanga) k v dreapta
    | cheie > k = BNode stanga k v (delete cheie dreapta)
    | otherwise = BNode stanga k Nothing dreapta


  toList arbore = parcurge arbore []
    where
      parcurge Empty rest = rest
      parcurge (BNode stanga k v dreapta) rest =
        parcurge stanga mijloc
        where
          mijloc = case v of
            Nothing -> parcurge dreapta rest
            Just valoare -> (k, valoare) : parcurge dreapta rest


