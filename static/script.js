
function increament(){
    let counter = document.getElementsByName("counter")[0];
    let count = Number(counter.textContent);
    count++;
    counter.textContent=count;
}
function decrement(){
    let counter = document.getElementsByName("counter")[0];
    let count = Number(counter.textContent);
    count--;
    counter.textContent=count;
}