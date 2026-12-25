// Assombrit tout ce qui se trouve dans le cube : sol, murs, meubles, garde.
Shader "Belhorizon/Obscurite"
{
    Properties { _Couleur ("Couleur", Color) = (0.01, 0.02, 0.07, 0.88) }
    SubShader
    {
        // Avant les autres objets transparents : les cônes de vision restent lisibles dans le noir.
        Tags { "RenderPipeline" = "UniversalPipeline" "Queue" = "Transparent-20" "RenderType" = "Transparent" "DisableBatching" = "True" }
        Pass
        {
            Cull Front
            ZTest Always
            ZWrite Off
            Blend SrcAlpha OneMinusSrcAlpha

            HLSLPROGRAM
            #pragma vertex Sommet
            #pragma fragment Pixel
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DeclareDepthTexture.hlsl"

            CBUFFER_START(UnityPerMaterial)
                half4 _Couleur;
            CBUFFER_END

            float4 Sommet(float3 position : POSITION) : SV_POSITION { return TransformObjectToHClip(position); }

            half4 Pixel(float4 position : SV_POSITION) : SV_Target
            {
                float2 uv = GetNormalizedScreenSpaceUV(position);
                float profondeur = SampleSceneDepth(uv);
                #if !UNITY_REVERSED_Z
                    profondeur = lerp(UNITY_NEAR_CLIP_VALUE, 1, profondeur);
                #endif
                float3 monde = ComputeWorldSpacePosition(uv, profondeur, UNITY_MATRIX_I_VP);
                float3 dansCube = abs(TransformWorldToObject(monde));
                clip(0.5 - max(dansCube.x, max(dansCube.y, dansCube.z)));
                // Le téléphone et l'ordinateur, tenus tout près des yeux, restent éclairés.
                clip(LinearEyeDepth(profondeur, _ZBufferParams) - 0.19);
                return _Couleur;
            }
            ENDHLSL
        }
    }
}
