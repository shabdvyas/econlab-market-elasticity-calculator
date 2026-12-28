def elasticity(name,p1,q1,p2,q2):
    e=((q2-q1)/((q1+q2)/2))/((p2-p1)/((p1+p2)/2))
    kind="elastic" if abs(e)>1 else ("unit elastic" if abs(e)==1 else "inelastic")
    print(f"{name:16s} price {p1}->{p2} qty {q1}->{q2} elasticity {e:.2f} ({kind}) revenue {p1*q1}->{p2*q2}")
def main():
    elasticity("Salt",20,100,24,98)
    elasticity("Restaurant meal",500,100,600,70)
    elasticity("Petrol",100,50,110,47)
    elasticity("Movie ticket",200,1000,250,750)
    elasticity("Mobile data",299,100,349,92)
if __name__=="__main__": main()
