class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        respuesta = []
        contadorElementos = {}

        # [ [], [], [], []]  <- elementos
        #   0  1 ..  n.  <- frecuencia
        bins = []
        for i in range(0, len(nums) + 1):
            bins.append([])


        for numero in nums:
            if numero in contadorElementos:
                contadorElementos[numero] +=1 
            else:
                contadorElementos[numero] = 1


        for key, value in contadorElementos.items():
            bins[value].append(key)

        #Now get the k elements
        for i in range(len(bins) - 1, -1, -1):
            for value in bins[i]:
                respuesta.append(value)
                if len(respuesta) == k:
                    return respuesta

        return respuesta
