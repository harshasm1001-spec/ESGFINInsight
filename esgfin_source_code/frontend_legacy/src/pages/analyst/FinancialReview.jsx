import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import ScoreCard from "../../components/ScoreCard";


import {

getCompanies

} from "../../services/adminService";


import {

getFinancialAnalysis,

getFinancialScore,

getFinancialVerification,

approveFinancial,

rejectFinancial

} from "../../services/financialService";





function FinancialReview(){



const [companies,setCompanies]=useState([]);

const [companyId,setCompanyId]=useState("");


const [financial,setFinancial]=useState(null);

const [score,setScore]=useState(null);

const [verification,setVerification]=useState(null);


const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);







useEffect(()=>{


loadCompanies();


},[]);







const loadCompanies = async()=>{


try{


const data = await getCompanies();


setCompanies(data || []);


}

catch(error){


console.log(error);


setMessage(
"Unable to load companies"
);


}


};









const loadFinancial = async()=>{


if(!companyId){


setMessage(
"Select company first"
);


return;


}



try{


setLoading(true);

setMessage("");



const financialData = await getFinancialAnalysis(

companyId

);



const scoreData = await getFinancialScore(

companyId

);



const verificationData = await getFinancialVerification(

companyId

);





setFinancial(financialData);


setScore(scoreData);


setVerification(verificationData);



}


catch(error){


console.log(error);


setMessage(

"Unable to load financial assessment"

);


}

finally{


setLoading(false);


}



};









const approve = async()=>{


try{


await approveFinancial(companyId);


setMessage(
"Financial approved successfully"
);


}

catch(error){

console.log(error);

}


};









const reject = async()=>{


try{


await rejectFinancial(companyId);


setMessage(
"Financial rejected"
);


}

catch(error){

console.log(error);

}


};









return(


<DashboardLayout>





<h1>

Financial Review

</h1>



<p>

Analyst verification of financial compliance assessment

</p>










<ChartCard title="Select Company">





<label>

Company

</label>





<select


value={companyId}


onChange={(e)=>

setCompanyId(e.target.value)

}


>


<option value="">

Select Company

</option>




{

companies.map(

(company)=>(


<option

key={company.id}

value={company.id}

>


{company.company_name}

</option>


)

)

}



</select>









<button


className="primary-btn"


onClick={loadFinancial}


disabled={loading}


>



{

loading

?

"Loading..."

:

"View Financial Score"

}



</button>








{

message &&


<p>

{message}

</p>


}





</ChartCard>













{

score &&


<div className="score-grid">



<ScoreCard


title="Financial Compliance Score"


score={

score.financial_compliance_score ||

score.financial_score ||

0

}


description="Overall financial performance"


icon="💰"


/>



</div>


}













{

score &&


<ChartCard title="Financial Ratio Analysis">





<table className="data-table">


<thead>

<tr>


<th>

Ratio

</th>


<th>

Score

</th>


</tr>


</thead>





<tbody>





<tr>

<td>

Current Ratio

</td>

<td>

{

score.current_ratio_score?.toFixed(2)

}

</td>

</tr>






<tr>

<td>

Cash Ratio

</td>

<td>

{

score.cash_ratio_score?.toFixed(2)

}

</td>

</tr>







<tr>

<td>

Net Profit Margin

</td>

<td>

{

score.net_profit_margin_score?.toFixed(2)

}

</td>

</tr>







<tr>

<td>

Return on Assets (ROA)

</td>

<td>

{

score.roa_score?.toFixed(2)

}

</td>

</tr>







<tr>

<td>

Debt to Equity Ratio

</td>

<td>

{

score.debt_to_equity_score?.toFixed(2)

}

</td>

</tr>







<tr>

<td>

Asset Turnover Ratio

</td>

<td>

{

score.asset_turnover_score?.toFixed(2)

}

</td>

</tr>







</tbody>


</table>






</ChartCard>


}













{

verification &&


<ChartCard title="Verification Status">





<p>

Status:

<b>

{

verification.status ||

"Pending"

}

</b>

</p>







<p>

Remarks:

{

verification.remarks ||

"No remarks"

}

</p>







<button

className="primary-btn"

onClick={approve}

>

Approve Financial

</button>







<button


className="primary-btn"


style={{

marginLeft:"15px",

background:"#e63946"

}}


onClick={reject}

>


Reject Financial

</button>






</ChartCard>


}









</DashboardLayout>


);


}



export default FinancialReview;