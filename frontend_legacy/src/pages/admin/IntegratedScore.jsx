import { useEffect, useState } from "react";

import DashboardLayout from "../../layouts/DashboardLayout";
import ChartCard from "../../components/ChartCard";
import ScoreCard from "../../components/ScoreCard";

import {
    getCompanies
} from "../../services/adminService";

import {
    generateIntegratedAssessment
} from "../../services/integratedService";


function IntegratedScore(){

    const [companies,setCompanies] = useState([]);

    const [companyId,setCompanyId] = useState("");

    const [documentId,setDocumentId] = useState(15);

    const [assessment,setAssessment] = useState(null);

    const [message,setMessage] = useState("");

    const [loading,setLoading] = useState(false);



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




    const generateScore = async()=>{


        if(!companyId){

            setMessage(
                "Select company first"
            );

            return;

        }



        try{


            setLoading(true);

            setMessage("");



            const result = await generateIntegratedAssessment(

                companyId,

                documentId

            );



            setAssessment(result);



        }

        catch(error){

            console.log(error);


            setMessage(
                "Unable to generate ESGFIN assessment"
            );


        }


        finally{

            setLoading(false);

        }


    };





    return(

        <DashboardLayout>


            <h1>
                Integrated ESGFIN Score
            </h1>


            <p>
                Combined ESG readiness and financial compliance assessment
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

                        companies.map((company)=>(

                            <option

                                key={company.id}

                                value={company.id}

                            >

                                {company.company_name}

                            </option>

                        ))

                    }


                </select>



                <br/>


                <label>
                    Document ID
                </label>


                <input

                    type="number"

                    value={documentId}

                    onChange={(e)=>
                        setDocumentId(e.target.value)
                    }

                />



                <br/>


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

                        "Generate ESGFIN Score"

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

                assessment &&


                <div className="score-grid">



                    <ScoreCard

                        title="ESG Score"

                        score={
                            assessment.esg_score || 0
                        }

                        description="ESG Readiness"

                        icon="🌱"

                    />



                    <ScoreCard

                        title="Financial Score"

                        score={
                            assessment.financial_score || 0
                        }

                        description="Financial Compliance"

                        icon="💰"

                    />




                    <ScoreCard

                        title="Integrated ESGFIN"

                        score={
                            assessment.integrated_esgfin_score ||
                            assessment.integrated_score ||
                            0
                        }

                        description="Overall Performance"

                        icon="⭐"

                    />


                </div>


            }





            {

                assessment &&


                <ChartCard title="Performance Category">


                    <h2>

                        {

                            assessment.performance_category ||

                            "Not Available"

                        }


                    </h2>


                </ChartCard>


            }





        </DashboardLayout>

    );


}


export default IntegratedScore;