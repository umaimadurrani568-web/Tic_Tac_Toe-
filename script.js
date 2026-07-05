const cells=document.querySelectorAll(".cell");
const status=document.getElementById("status");

let currentPlayer="X";
let gameActive=true;

const winPatterns=[
[0,1,2],
[3,4,5],
[6,7,8],
[0,3,6],
[1,4,7],
[2,5,8],
[0,4,8],
[2,4,6]
];

cells.forEach((cell,index)=>{
cell.addEventListener("click",()=>play(index));
});

function play(index){
if(cells[index].textContent!=""||!gameActive) return;

cells[index].textContent=currentPlayer;

if(checkWinner()){
status.textContent=currentPlayer+" Wins!";
gameActive=false;
return;
}

if([...cells].every(c=>c.textContent!="")){
status.textContent="Draw!";
gameActive=false;
return;
}

currentPlayer=currentPlayer==="X"?"O":"X";
status.textContent="Player "+currentPlayer+" Turn";
}

function checkWinner(){
return winPatterns.some(pattern=>{
return pattern.every(i=>cells[i].textContent===currentPlayer);
});
}

function restartGame(){
cells.forEach(cell=>cell.textContent="");
currentPlayer="X";
gameActive=true;
status.textContent="Player X Turn";
}
