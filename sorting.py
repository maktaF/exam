def early(a,b,descending):
    if descending:
        return a>b
    else:
        return a<b

def quick(a,descending=None):
    regulate(a,0,len(a)-1,descending)

def regulate(a,left,right,descending):
    if left>=right:
        return
    supporting=a[(left+right)//2]
    i=left
    j=right
    while i<=j:
        while early(a[i],supporting,descending):
            i+=1
        while early(supporting,a[j],descending):
            j-=1
        if i<=j:
            a[i],a[j]=a[j],a[i]
            i+=1
            j-=1
    regulate(a,left,j,descending)
    regulate(a,i,right,descending)