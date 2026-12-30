# 11 폴더에서 실행. 각 열은 서로 다른 가상 시료입니다.
x <- rbind(P1=c(3,4,5,5,6,7), P2=c(8,7,9,6,5,7), P3=c(2,4,3,4,2,3))
colnames(x) <- c("A1","A2","A3","B1","B2","B3")
g <- rep(c("A","B"), each=3)
ink <- c("#146792","#C25428")
panel <- function(file, draw) {
  png(paste0(file,".png"), 900, 680, res=135)
  on.exit(dev.off())
  par(mar=c(4,4,2,1), las=1, fg="#173344")
  draw()
}
panel("bar", function() {
  barplot(tapply(x[1,],g,mean),col=ink,ylim=c(0,8),ylab="Mean P1 (log2 intensity)",border=NA)
})
panel("dot", function() {
  plot(rep(1:2,each=3)+rep(c(-.06,0,.06),2), x[1,], xlim=c(.5,2.5),
       ylim=c(0,8),xaxt="n",pch=19,cex=1.6,col=rep(ink,each=3),
       ylab="P1 (log2 intensity)",xlab="Group",bty="l")
  axis(1,1:2,c("A","B"))
  segments(c(.8,1.8),c(4,6),c(1.2,2.2),c(4,6),lwd=2)
})
z <- t(scale(t(x)))
panel("heat", function() {
  pal <- colorRampPalette(c("#166695","white","#C25428"))(101)
  image(1:6,1:3,t(z[3:1,]),zlim=c(-2,2),col=pal,axes=FALSE,xlab="",ylab="")
  axis(1,1:6,colnames(x)); axis(2,1:3,rev(rownames(x)))
  title("Row z-score    blue -2    white 0    orange +2",cex.main=.9)
})
panel("scatter", function() {
  plot(x[1,],x[2,],pch=19,col=rep(ink,each=3),cex=1.4,
       xlab="P1 (log2 intensity)",ylab="P2 (log2 intensity)",bty="l")
  text(x[1,],x[2,],labels=colnames(x),pos=ifelse(x[2,]==9,1,3),cex=.8)
})
write.csv(x,"intensity.csv")
