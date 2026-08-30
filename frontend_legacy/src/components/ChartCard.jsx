function ChartCard({

title,

children

}){


return(


<div className="chart-card">



<h2>

{title}

</h2>




<div className="chart-content">


{children}


</div>




</div>


);


}



export default ChartCard;