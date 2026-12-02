import qualified Data.Map.Strict as Map
import Data.List (sortOn)

main = interact $ unlines . map show . solve . map read . lines

solve :: [Int] -> [Int]
solve xs =
  map fst $ sortOn snd $
  Map.toList $ Map.fromListWith (+) [(x, 1) | x <- xs]

