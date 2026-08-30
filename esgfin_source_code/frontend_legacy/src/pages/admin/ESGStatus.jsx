import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import ScoreCard from "../../components/ScoreCard";


import {
    getCompanies,
    getDocuments
} from "../../services/adminService";


import {
    getESGScore
} from "../../services/esgService";





function ESGStatus(){



const [companies,setCompanies]=useState([]);

const [documents,setDocuments]=useState([]);

const [companyId,setCompanyId]=useState("");

const [documentId,setDocumentId]=useState("");

const [score,setScore]=useState(null);

const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);







useEffect(()=>{

loadData();

},[]);








const loadData = async()=>{


try{


const companyData = await getCompanies();

const documentData = await getDocuments();



setCompanies(companyData || []);

setDocuments(documentData || []);



}

catch(error){


console.log(error);


setMessage(
"Unable to load company data"
);


}



};









const selectCompany=(id)=>{


setCompanyId(id);



const brsrDocument = documents.find(

doc =>

doc.company_id === Number(id)

&&

doc.document_type === "BRSR"

);





if(brsrDocument){


setDocumentId(brsrDocument.id);

setMessage("");



}

else{


setDocumentId("");

setScore(null);


setMessage(
"BRSR document not uploaded for this company"
);



}



};









const generateScore = async()=>{


if(!documentId){


setMessage(
"Please select company with BRSR document"
);


return;


}



try{


setLoading(true);

setMessage("");




const response = await getESGScore(

documentId

);



console.log(
"ESG SCORE RESPONSE",
response
);



setScore(response);



}

catch(error){


console.log(
"ESG SCORE ERROR",
error
);



setMessage(
"Unable to generate ESG score"
);



}

finally{


setLoading(false);


}



};










return(


<DashboardLayout>



<h1>

ESG Assessment

</h1>



<p>

Generate ESG Readiness Score from uploaded BRSR document

</p>









<ChartCard title="Select Company">





<select


value={companyId}


onChange={(e)=>

selectCompany(e.target.value)

}


>



<option value="">

Select Company

</option>




{

companies.map(company=>(


<option

key={company.id}

value={company.id}

>


{company.company_name}


</option>


))


}




</select>








<br/><br/>






<button


className="primary-btn"


onClick={generateScore}


disabled={loading}


>



{

loading

?

"Generating..."

:

"Generate ESG Score"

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


title="Overall ESG Score"


score={

score.final_esg_score || 0

}


description="Final ESG Fusion Score"


icon="⭐"


/>







<ScoreCard


title="Qualitative ESG Score"


score={

score.qualitative_esg_score || 0

}


description="BRSR Evidence Assessment"


icon="📄"


/>








<ScoreCard


title="Quantitative ESG Score"


score={

score.quantitative_esg_score || 0

}


description="ESG Metrics Assessment"


icon="📊"


/>








<ScoreCard


title="Environmental Score"


score={

score.environmental_score || 0

}


description="Environmental Performance"


icon="🌱"


/>








<ScoreCard


title="Social Score"


score={

score.social_score || 0

}


description="Social Performance"


icon="👥"


/>








<ScoreCard


title="Governance Score"


score={

score.governance_score || 0

}


description="Governance Performance"


icon="🏛️"


/>






</div>



}







</DashboardLayout>


);



}



export default ESGStatus;