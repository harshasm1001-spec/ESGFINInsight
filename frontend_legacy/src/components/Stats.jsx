function Stats(){


const data=[

{
number:"50+",
text:"Companies Assessed"
},

{
number:"17",
text:"ESG Indicators"
},

{
number:"6",
text:"Financial Ratios"
},

{
number:"100%",
text:"Audit Traceability"
}

];



return(

<section className="stats">


{

data.map((item,index)=>(


<div className="stat-card" key={index}>


<h2>

{item.number}

</h2>


<p>

{item.text}

</p>


</div>


))

}


</section>

);


}


export default Stats;