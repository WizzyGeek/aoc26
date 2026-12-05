import Data.List (sortBy)

-- freq :: (Eq a) => [a] -> [(a, Int)]
freq [] = []
freq (n:ns) =
    let prev = freq ns
        updated = map (\(x, y) -> (x, y + 1)) (filter (\(x, _) -> x == n) prev)
        ne = (if length updated /= 1 then [(n, 1)] else updated)
    in ne ++ [(x, y) | (x, y) <- prev, x /= n]

main = do
    cont <- fmap lines (readFile "day1/inp.txt")
    let nums = map read cont :: [Int]
    -- print $ freq nums
    let ranked = sortBy (\(_, a) (_, b) -> compare a b) (freq nums) :: [(Int, Int)]

    print $ map (\r3 -> foldr (*) 1 (map (fst) r3)) [take 3 ranked, take 3 $ reverse ranked]