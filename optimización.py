def propose_optimizations(issues):
 optimizations = []
 for location, count in issues.items():
     if count > 5:
         optimizations.append(f"Aumentar la frecuencia de buses en {location}")
         return optimizations
     
if __name__ == "__main__":
 optimizations = propose_optimizations(issues)
 print(optimizations)
 
 
